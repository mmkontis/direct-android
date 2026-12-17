package co.local.dminbox;

import android.accessibilityservice.AccessibilityService;
import android.content.Context;
import android.graphics.Rect;
import android.graphics.PixelFormat;
import android.os.Handler;
import android.os.Looper;
import android.view.*;
import android.view.accessibility.*;
import android.widget.*;
import java.util.*;
import static co.local.dminbox.LaunchActivity.*;

public final class FocusService extends AccessibilityService {
    private static final String IG="com.instagram.android";
    private static FocusService current;
    private final Handler handler=new Handler(Looper.getMainLooper());
    private final Runnable render=this::review;
    private final Runnable guard=new Runnable(){
        public void run(){
            if(panels.isEmpty() || paused)return;
            AccessibilityNodeInfo n=getRootInActiveWindow();
            if(n==null || n.getWindowId()!=window || !IG.equals(String.valueOf(n.getPackageName()))) {
                clear(); return;
            }
            handler.postDelayed(this,100);
        }
    };
    private boolean paused=false;
    private int window=-1;
    private final Map<String,Panel> panels=new HashMap<>();

    // ADB diagnostics contain only state, counts and our own panel geometry.
    private String phase="waiting";
    private int checks;
    private String trayStatus="idle";
    @Override protected void dump(java.io.FileDescriptor fd, java.io.PrintWriter out, String[] args) {
        out.println("DMInbox phase="+phase+" checks="+checks+" paused="+paused+" tray="+trayStatus);
        for(Map.Entry<String,Panel> item:panels.entrySet())
            out.println(item.getKey()+" "+item.getValue().bounds.toShortString());
    }
    static boolean connected() {return current!=null;}
    static void resumeFocus() {
        if (current!=null) { current.paused=false; current.schedule(); }
    }
    @Override protected void onServiceConnected() { current=this; schedule(); }
    @Override public void onAccessibilityEvent(AccessibilityEvent event) {
        if (!paused && IG.contentEquals(event.getPackageName()==null?"":event.getPackageName())) schedule();
    }
    private void schedule() {
        if (!handler.hasCallbacks(render)) handler.postDelayed(render,24);
    }
    @Override public void onInterrupt() { clear(); }
    @Override public void onDestroy() {
        handler.removeCallbacksAndMessages(null); clear();
        if (current==this) current=null;
        super.onDestroy();
    }
    private void pause() {paused=true; clear();}
    private void clear() {
        for (Panel p:panels.values()) p.close();
        panels.clear(); window=-1; handler.removeCallbacks(guard);
    }
    private static AccessibilityNodeInfo find(AccessibilityNodeInfo root,String id) {
        for (AccessibilityNodeInfo n:root.findAccessibilityNodeInfosByViewId(IG+":id/"+id))
            if (n.isVisibleToUser()) return n;
        return null;
    }
    private static boolean selected(AccessibilityNodeInfo root,String id) {
        AccessibilityNodeInfo n=find(root,id); return n!=null && n.isSelected();
    }
    private static Rect box(AccessibilityNodeInfo n) {
        Rect b=new Rect(); if(n!=null)n.getBoundsInScreen(b); return b;
    }
    // Compose test tags can be virtual nodes, not Android resource IDs. Only follow
    // full-width layout containers above the first chat, never the chat row subtrees.
    private int visited;
    private Rect inspectRow(AccessibilityNodeInfo row,Rect title,Rect bar,int depth) {
        if(row==null || depth>9 || ++visited>30 || !row.isVisibleToUser() || row.isClickable())return null;
        int w=bar.width();
        Rect b=box(row);
        if(b.width()<w*.92 || b.bottom<=title.bottom || b.top>title.bottom+w*.27)return null;
        int count=row.getChildCount();
        if(b.top>=title.bottom-1 && b.bottom<bar.top && b.height()>=w*.24 && b.height()<=w*.56) {
            int cards=0;
            for(int j=0;j<Math.min(6,count);j++){
                Rect card=box(row.getChild(j));
                if(Layout.card(w,b.height(),card.width(),card.height())) cards++;
            }
            trayStatus="cards="+cards+" rect="+b.toShortString();
            if(Layout.tray(w,b.height(),b.width(),cards,false,true))return b;
        }
        if(b.height()<w*.24)return null;
        for(int i=0;i<Math.min(5,count);i++){
            Rect found=inspectRow(row.getChild(i),title,bar,depth+1);
            if(found!=null)return found;
        }
        return null;
    }
    private Rect tray(AccessibilityNodeInfo root,Rect title,Rect bar) {
        visited=0; trayStatus="none";
        AccessibilityNodeInfo list=find(root,"list_container");
        if(list==null) list=find(root,"refreshable_container");
        if(list==null) {trayStatus="noList";return null;}
        Rect r=inspectRow(list,title,bar,0);
        trayStatus+=" nodes="+visited;
        return r;
    }
    private void review() {
        if (paused) return;
        try {
            checks++; phase="inactive";
            AccessibilityNodeInfo root=getRootInActiveWindow();
            if(root==null || !IG.equals(String.valueOf(root.getPackageName()))) { clear(); return; }
            phase="noBar";
            AccessibilityNodeInfo bar=find(root,"tab_bar");
            if(bar==null){clear();return;}
            phase="noDirect";
            if(find(root,"direct_tab")==null) {clear();return;}
            boolean direct=selected(root,"direct_tab");
            boolean other=selected(root,"feed_tab")||selected(root,"clips_tab")||
                          selected(root,"search_tab")||selected(root,"profile_tab");
            AccessibilityNodeInfo title=find(root,"direct_inbox_action_bar");
            Layout.Mode mode=Layout.mode(true,direct,other,title!=null);
            phase="selection dm="+direct+" other="+other+" title="+(title!=null);
            if(mode==Layout.Mode.NONE){clear();return;}
            Rect bottom=box(bar), frame=box(root);
            phase="geometry "+frame.toShortString()+" bar="+bottom.toShortString();
            if(frame.left!=0 || frame.top!=0 || frame.width()!=getResources().getDisplayMetrics().widthPixels || frame.isEmpty() || bottom.width()<frame.width()*.88 || bottom.height()<dp(this,30)
                || bottom.top<frame.height()*.5 || frame.width()>frame.height()) {clear();return;}
            if(window!=root.getWindowId()){clear();window=root.getWindowId();}
            Map<String,Rect> wanted=new HashMap<>();
            if (mode==Layout.Mode.AWAY) {
                wanted.put("away",frame);
            } else {
                wanted.put("bar",bottom);
                Rect notes=tray(root,box(title),bottom);
                if(notes!=null) wanted.put("notes",notes);
                Rect preview=box(find(root,"direct_quick_snap_consumption_preview"));
                if(preview.width()>0 && preview.width()<frame.width()/3 && preview.top>frame.height()/2
                    && preview.intersect(0,0,frame.right,bottom.top)) wanted.put("snap",preview);
            }
            for(String key:new ArrayList<>(panels.keySet())) {
                if(!panels.get(key).bounds.equals(wanted.get(key)))panels.remove(key).close();
            }
            for(Map.Entry<String,Rect> e:wanted.entrySet())
                if(!panels.containsKey(e.getKey())) panels.put(e.getKey(),new Panel(e.getKey(),e.getValue()));
            phase=mode.name();
            if(!handler.hasCallbacks(guard)) handler.postDelayed(guard,100);
        } catch(RuntimeException staleWindow) {
            phase="error "+staleWindow.getClass().getSimpleName();
            for(Throwable t=staleWindow;t!=null;t=t.getCause()) {
                if(t.getStackTrace().length>0) phase+=" "+t.getClass().getSimpleName()+" "+t.getStackTrace()[0].toString();
            }
            for(StackTraceElement where:staleWindow.getStackTrace()) {
                if(where.getClassName().startsWith("co.local.dminbox")) {phase+=" line="+where.getLineNumber();break;}
            }
            clear();
        }
    }

    private View cover(Context ctx,String type) {
        LinearLayout v=new LinearLayout(ctx);
        v.setOrientation(LinearLayout.VERTICAL); v.setGravity(Gravity.CENTER);
        v.setBackgroundColor(NAVY); v.setClickable(true);
        if(type.equals("away")){
            v.addView(label(ctx,"Messages only",28,WHITE,true));
            TextView desc=label(ctx,"Other tabs are paused.",16,GRAY,false);
            desc.setPadding(0,dp(ctx,12),0,dp(ctx,28)); v.addView(desc);
            v.addView(button(ctx,"Return to messages",b->open(this)));
            TextView stop=label(ctx,"Pause focus",16,WHITE,false);
            stop.setMinHeight(dp(ctx,60)); stop.setOnClickListener(b->pause()); v.addView(stop);
        } else if(type.equals("bar")){
            v.setOrientation(LinearLayout.HORIZONTAL);
            v.setPadding(dp(ctx,22),0,dp(ctx,12),dp(ctx,10));
            TextView text=label(ctx,"Messages",17,MINT,true);
            text.setGravity(Gravity.CENTER_VERTICAL); v.addView(text,new LinearLayout.LayoutParams(0,-1,1));
            TextView stop=label(ctx,"Pause focus",14,WHITE,false);
            stop.setOnClickListener(b->pause()); v.addView(stop,dp(ctx,108),dp(ctx,48));
        } else if(type.equals("notes")){
            v.addView(label(ctx,"DM Inbox",15,MINT,true));
            TextView text=label(ctx,"Messages only",25,WHITE,true);
            text.setPadding(0,dp(ctx,5),0,0); v.addView(text);
        } else {
            v.setBackgroundColor(0xff162b3c);
            v.addView(label(ctx,"DM",14,MINT,true));
        }
        return v;
    }
    // Use the accessibility service window token. Non-focusable panels leave the system
    // controls available. The guard removes them on losing the target Instagram window.
    private final class Panel {
        final Rect bounds;
        final WindowManager wm;
        final View view;
        Panel(String type,Rect bounds) {
            this.bounds=new Rect(bounds);
            wm=getSystemService(WindowManager.class);
            view=cover(FocusService.this,type);
            WindowManager.LayoutParams p=new WindowManager.LayoutParams(bounds.width(),bounds.height(),
                    WindowManager.LayoutParams.TYPE_ACCESSIBILITY_OVERLAY,
                    WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE |
                    WindowManager.LayoutParams.FLAG_NOT_TOUCH_MODAL |
                    WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN,
                    PixelFormat.OPAQUE);
            p.setFitInsetsTypes(0);
            p.layoutInDisplayCutoutMode=WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_ALWAYS;
            p.gravity=Gravity.TOP|Gravity.LEFT;
            p.x=bounds.left; p.y=bounds.top;
            p.setTitle("DM Inbox "+type);
            wm.addView(view,p);
        }
        void close() {
            try {wm.removeViewImmediate(view);} catch(IllegalArgumentException alreadyRemoved) { }
        }
    }
}
