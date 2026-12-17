package co.local.dminbox;

import android.app.Activity;
import android.content.*;
import android.graphics.*;
import android.graphics.drawable.GradientDrawable;
import android.net.Uri;
import android.os.Bundle;
import android.provider.Settings;
import android.view.*;
import android.widget.*;

public final class LaunchActivity extends Activity {
    private boolean waiting;
    static final int NAVY=0xff0d1b2b, MINT=0xff79efd2, WHITE=0xfff6f9ff, GRAY=0xffb3c2d4;
    static int dp(Context c, int n) {return Math.round(c.getResources().getDisplayMetrics().density*n);}
    static TextView label(Context c,String s,int size,int color,boolean bold) {
        TextView v=new TextView(c);
        v.setText(s); v.setTextSize(size); v.setTextColor(color);
        v.setTypeface(Typeface.create("sans-serif",bold?Typeface.BOLD:Typeface.NORMAL));
        v.setGravity(Gravity.CENTER); v.setIncludeFontPadding(false);
        return v;
    }
    static TextView button(Context c,String s,View.OnClickListener action) {
        TextView v=label(c,s,15,NAVY,true);
        GradientDrawable bg=new GradientDrawable(); bg.setColor(MINT); bg.setCornerRadius(dp(c,24));
        v.setBackground(bg); v.setPadding(dp(c,20),0,dp(c,20),0); v.setMinHeight(dp(c,48));
        v.setOnClickListener(action); v.setFocusable(true);
        return v;
    }
    static void open(Context c) {
        try {
            c.startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse("instagram://direct-inbox"))
                .setPackage("com.instagram.android").addFlags(Intent.FLAG_ACTIVITY_NEW_TASK));
        } catch (ActivityNotFoundException | SecurityException ex) {
            Toast.makeText(c,"Open or update Instagram to use DM Inbox.",Toast.LENGTH_LONG).show();
        }
    }
    private void go() {
        FocusService.resumeFocus();
        open(this);
        finish();
    }
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        if (FocusService.connected()) { go(); return; }
        ScrollView scroll=new ScrollView(this);
        scroll.setFillViewport(true); scroll.setBackgroundColor(NAVY);
        LinearLayout p=new LinearLayout(this);
        p.setOrientation(LinearLayout.VERTICAL); p.setGravity(Gravity.CENTER);
        int h=dp(this,28); p.setPadding(h,dp(this,60),h,dp(this,60));
        ImageView icon=new ImageView(this); icon.setImageDrawable(getApplicationInfo().loadIcon(getPackageManager()));
        p.addView(icon,dp(this,76),dp(this,76));
        line(p,"Messages only",30,WHITE,true,24);
        line(p,"Hide Instagram’s tabs and Notes while you chat. If you swipe to another tab, you’ll see a button to return to Messages.",16,GRAY,false,16);
        line(p,"Allow screen access",18,WHITE,true,32);
        line(p,"Android Accessibility can expose screen content. DM Inbox uses Instagram layout IDs, selection and positions to place covers. It never reads message text, stores chats or connects to the internet.",15,GRAY,false,10);
        line(p,"Open Installed apps, choose DM Inbox and switch it on. Return here to start.",15,MINT,false,22);
        TextView settings=button(this,"Open Accessibility settings",v->{
            waiting=true;
            try {startActivity(new Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS));}
            catch (ActivityNotFoundException e) {waiting=false;}
        });
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-1,-2); lp.topMargin=dp(this,26);
        p.addView(settings,lp);
        TextView retry=line(p,"Start focus mode",16,WHITE,true,8);
        retry.setMinHeight(dp(this,48));
        retry.setOnClickListener(v->{
            if (FocusService.connected()) go();
            else Toast.makeText(this,"Enable DM Inbox in Accessibility first.",Toast.LENGTH_LONG).show();
        });
        scroll.addView(p); setContentView(scroll);
    }
    private TextView line(LinearLayout p,String text,int size,int color,boolean bold,int margin) {
        TextView v=label(this,text,size,color,bold);
        v.setLineSpacing(0,1.15f);
        LinearLayout.LayoutParams l=new LinearLayout.LayoutParams(-1,-2);
        l.topMargin=dp(this,margin); p.addView(v,l); return v;
    }
    @Override protected void onResume() {
        super.onResume();
        if (waiting && FocusService.connected() && !isFinishing()) go();
    }
}
