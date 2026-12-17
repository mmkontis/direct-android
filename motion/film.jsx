import React from 'react';
import {registerRoot,Composition,AbsoluteFill,useCurrentFrame,Img,OffthreadVideo,Sequence,staticFile} from 'remotion';
import '@fontsource/inter/latin-500.css';
import '@fontsource/inter/latin-700.css';
import '@fontsource/space-grotesk/latin-700.css';

const W=334,H=682, white='#fbfcff', muted='#afb4bf', bg='#0d1016',tile='#242831',ink='#161827',warm='#ff5838',blue='#5354ed';
const clamp=v=>Math.min(1,Math.max(0,v)), ease=v=>1-(1-clamp(v))**3;
const pos=(x,y,w,h,extra={})=>({position:'absolute',left:x,top:y,width:w,height:h,...extra});
const mid={display:'flex',justifyContent:'center',alignItems:'center'};
const display={fontFamily:'Space Grotesk',fontWeight:700,letterSpacing:'-.05em'};
const txt=(x,y,s,size=14,weight=500,color=white,st={})=><div style={pos(x,y,'auto','auto',{whiteSpace:'pre',fontWeight:weight,fontSize:size,lineHeight:1.16,color,...st})}>{s}</div>;
const box=(x,y,w,h,background,r=0,st={})=><div style={pos(x,y,w,h,{background,borderRadius:r,...st})}/>;
const art=(id,x,y,w,h=w,r=0,extra={})=><div style={pos(x,y,w,h,{borderRadius:r,overflow:'hidden',...extra})}>
 <Img src={staticFile('people.jpg')} style={pos(-w*(id%4)*1.04-.02*w,-h*Math.floor(id/4)*1.04-.02*h,w*4.16,h*4.16)}/></div>;
const ava=(id,x,y,w,ring=false)=><>{ring&&<>{box(x-4,y-4,w+8,w+8,'linear-gradient(45deg,#ffc900,#ff1345,#c310ec)',100)}{box(x-2,y-2,w+4,w+4,bg,100)}</>}{art(id,x,y,w,w,100)}</>;
const icons={
 plane:'M2 4H22L15 22 10 13ZM10 13 22 4',home:'M3 10 12 2 21 10V21H15V14H9V21H3Z',
 search:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0M15 15l6 6',
 camera:'M3 8Q3 6 5 6H8L10 3H14L16 6H19Q21 6 21 8V18Q21 20 19 20H5Q3 20 3 18ZM16 13a4 4 0 1 1-8 0 4 4 0 1 1 8 0',
 reels:'M7 3H17Q21 3 21 7V17Q21 21 17 21H7Q3 21 3 17V7Q3 3 7 3ZM3 9H21M6 3l4 6M13 3l4 6M10 12l5 3-5 3Z',
 heart:'M12 21C9 18 2 14 2 8A5.5 5.5 0 0 1 12 5A5.5 5.5 0 0 1 22 8C22 14 15 18 12 21Z',
 reply:'M19 18L21 22L15 20A9.5 9.5 0 1 1 19 18Z',back:'M21 12H3m8-8-8 8 8 8',
 plus:'M4 12H20M12 4V20',close:'M5 5L19 19M5 19L19 5',
 insta:'M9 2H15Q22 2 22 9V15Q22 22 15 22H9Q2 22 2 15V9Q2 2 9 2ZM17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0M18 6H18.1'};
const icon=(k,x,y,size=23,c=white)=><svg viewBox="0 0 24 24" style={pos(x,y,size,size)}><path d={icons[k]} stroke={c} strokeWidth="2" fill="none" strokeLinecap="round" strokeLinejoin="round"/></svg>;
const tabs=()=><>
 {box(0,614,W,68,bg)}{['home','reels','plane','search'].map((k,i)=><div key={i}>{icon(k,22+i*66,630)}</div>)}
 {ava(11,287,630,23)}{box(181,626,6,6,'#fa2949',6)}
</>;
const Search=({y=37,q='',active=false})=><>{box(13,y,308,37,tile,20)}{icon('search',26,y+9,19,muted)}{txt(55,y+10,q||(active?'':'Search'),15,500,q?white:muted)}
{active&&box(56+q.length*9,y+8,1.8,20,'#8686ff')}</>;
function Home({direct=false,t}){
 const x=136;
 return <>{box(0,0,W,H,'linear-gradient(145deg,#244175,#6656a5 40%,#dc988a 72%,#ee8461)')}
 {box(-130,330,680,600,'linear-gradient(120deg,#ffcc94,#ae4a61 50%,#2c3669)',300,{transform:'rotate(-45deg)'})}
 {txt(0,83,t<19?'9:41':'9:45',67,500,white,{width:W,textAlign:'center',letterSpacing:-4})}
 {txt(0,168,'Thursday, July 23',14,500,white,{width:W,textAlign:'center'})}
 {box(x,380,62,62,direct?blue:'radial-gradient(circle at 20% 100%,#ffca36,#fd2856 48%,#8d28fc)',18)}
 {icon(direct?'plane':'insta',x+9,389,44)}{txt(0,452,direct?'Direct':'Instagram',14,700,white,{textAlign:'center',width:W})}
 {box(22,569,290,74,'#ffffff2e',32)}{['camera','search','heart','plane'].map((k,i)=><div key={i}>{box(37+71*i,582,48,48,['#333647','#184cbe','#e54571','#297fdd'][i],17)}{icon(k,49+71*i,594,24)}</div>)}</>
}
function Feed(){
 return <>{txt(15,42,'Instagram',25,700,white,{letterSpacing:-1.6})}{icon('heart',291,45)}
 {[11,3,9,7].map((id,i)=><div key={i}>{ava(id,19+i*82,92,54,i!==0)}{txt(20+i*82,158,['Your story','Nora','Rides','Sam'][i],11)}</div>)}
 {ava(1,15,193,29)}{txt(55,199,'weekend.club',14,700)}{art(14,0,234,334)}
 {icon('heart',14,580)}{icon('reply',52,580)}{icon('plane',90,580)}{tabs()}</>
}
const names=['burger','pizza','cake'];
const creators=['keilapachecoeats','doughj0e','keilapachecoeats'];
function Explore(){
 return <><Search/>{[13,'burger',15,'cake',10,12,14,9,'pizza',4,1,7,0,11,8].map((item,i)=>{
 const x=(i%3)*112,y=88+Math.floor(i/3)*139;
 return <div key={i} style={pos(x,y,110,137,{overflow:'hidden'})}>{typeof item==='number'?art(item,-14,0,137):<><Img src={staticFile(item+'.jpg')} style={{width:110,height:137,objectFit:'cover'}}/>{icon('reels',84,6,18)}</>}</div>})}{tabs()}</>
}
function Reel({index}){
 const name=names[index];
 return <><OffthreadVideo src={staticFile(name+'.mp4')} muted style={pos(0,0,W,620,{objectFit:'cover'})}/>
 {box(0,0,W,617,'linear-gradient(#0009,transparent 23%,transparent 55%,#000c)')}
 {txt(17,44,'Reels',22,700)}{icon('camera',286,46)}
 {['heart','reply','plane'].map((k,i)=><div key={i}>{icon(k,291,337+63*i,27)}</div>)}
 {txt(18,530,'@'+creators[index],15,700)}{txt(18,556,['That first bite','All you knead and more','Desserts by Clément'][index],14)}
 {txt(18,584,'Instagram Reel  ·  Excerpt',11,500,'#eee')}{tabs()}</>
}
function Lookup({t,direct}){
 const q='Leo'.slice(0,Math.floor(clamp(t/.58)*3));
 return <><Search active q={q}/>{txt(18,100,'Accounts',14,700,muted)}
 {t>.16&&<>{ava(2,22,141,48,!direct)}{txt(86,145,'leo.chen',16,700)}{txt(86,167,'Leo Chen',14,500,muted)}</>}
 {keyboard()}</>
}
function Profile({post}){
 return <>{icon('back',15,43)}{txt(55,42,'leo.chen',19,700)}{ava(2,19,93,76,true)}
 {txt(119,96,'Leo Chen',17,700)}{txt(119,128,'  42          816          390',14,700)}
 {txt(120,147,'posts      followers    following',12,500,muted)}
 {txt(16,190,'Film, food & ferry rides',14)}{box(14,226,148,34,tile,9)}{box(169,226,151,34,tile,9)}
 {txt(47,235,'Following',14,700)}{txt(212,235,'Message',14,700)}
 {[12,13,14,15,9,1,10,4,8].map((id,i)=><div key={id}>{art(id,i%3*112,281+130*Math.floor(i/3),110,128)}</div>)}
 {post&&<>{box(0,0,W,H,'#000c')}{box(9,115,316,441,bg,18)}{ava(2,23,129,32)}{txt(65,136,'leo.chen',15,700)}{art(12,9,175,316)}{txt(21,508,'Last ferry out of Santorini.',15)}</>}</>
}
function keyboard(){
 return <>{box(0,438,W,244,'#21232c')}{['QWERTYUIOP','ASDFGHJKL','ZXCVBNM'].map((keys,k)=><div key={k}>{[...keys].map((l,j)=><div key={j} style={pos((334-keys.length*32)/2+j*32,450+k*53,29,44,{...mid,background:'#444752',borderRadius:7,fontSize:16})}>{l}</div>)}</div>)}
 {box(78,609,178,42,'#424552',9)}{txt(146,622,'space',13)}{txt(26,623,'123',15)}{txt(271,623,'return',14)}</>
}
const message='Still on for seven?';
function Chat({t,direct}){
 const send=direct?2.8:2.1, sent=t>=send;
 const draft=message.slice(0,Math.floor(clamp((t-.18)/(send-.55))*message.length));
 const y=386+221*ease((t-send)/.34);
 return <>{icon('back',13,45)}{ava(2,52,37,39,!direct)}{txt(103,39,'Leo Chen',16,700)}{txt(103,60,'leo.chen',12,500,muted)}{icon('camera',285,45)}
 {box(0,89,W,1,tile)}{txt(121,117,'YESTERDAY',11,500,muted)}
 {box(15,150,194,41,tile,21)}{txt(29,162,'Found a great new spot.',14)}
 {box(174,199,147,41,'#5356eb',21)}{txt(190,211,'Let’s go tomorrow',14)}
 {txt(146,268,'TODAY',11,500,muted)}
 {sent&&<div style={{opacity:ease((t-send)*8),transform:'translateY('+(1-ease((t-send)*5))*76+'px)'}}>{box(155,303,165,41,'#5356eb',21)}{txt(171,315,message,14)}{txt(287,352,'Sent',12,500,muted)}</div>}
 {box(10,y,314,44,tile,24)}{icon('camera',22,y+10,23)}
 {txt(57,y+14,sent||!draft?'Message…':draft,14,500,sent||!draft?muted:white)}{box(272,y+4,47,36,blue,22)}{icon('plane',285,y+11,21)}
 <div style={{transform:'translateY('+270*ease((t-send)/.34)+'px)'}}>{keyboard()}</div></>
}
function Story({t}){
 return <>{art(14,-168,26,670,670,0,{transform:'scale('+(1+t*.035)+')'})}{box(0,0,W,H,'linear-gradient(#0009,transparent 33%,#0005)')}{box(10,36,314,3,'#ffffff66')}{box(10,36,314*clamp(t/3),3,white)}
 {ava(2,14,49,32)}{txt(55,57,'leo.chen    1h',14,700)}{icon('close',297,54)}
 {txt(56,409,'Worth the ferry.',27,700,white,{transform:'rotate(-7deg)',textShadow:'0 2px 6px #0009'})}
 {box(14,602,258,41,'transparent',25,{border:'1px solid #fff9'})}{txt(30,615,'Send message',14)}{icon('heart',291,612)}</>
}
const titles=[
 [0,'You just need to\nmessage Leo.'],[3.2,'“Still on for seven?”'],[5,'You tap Search.'],[6.35,'Then you see this.'],
 [7.5,'How do you even\nbite that burger?'],[11.35,'Okay, one more.'],[13,'Is he dancing with\npizza dough?'],
 [15.55,'Now it’s a\ndessert review.'],[19,'You close the app.'],[21,'Wait. Leo!'],[23,'Back to Search.'],
 [25.25,'There he is.'],[26.8,'One quick look\nat his trip.'],[29.45,'Finally, you\nsend the message.'],[32.15,'And there’s\nhis Story.'],
 [35.4,'Now try Direct.'],[37.2,'Search Leo.'],[38.65,'Open the chat.'],[40,'“Still on for seven?”'],[42.4,'Sent.']
];
const taps=[[2.45,166,409],[5.06,234,642],[7.32,165,155],[22.75,166,410],[23.58,232,640],[23.97,102,57],[25.4,113,166],[27.12,57,334],[28.33,308,105],[29.24,241,245],[31.43,296,409],[32.17,71,55],[36.04,166,409],[37.25,85,101],[39.44,112,169],[42.28,296,409]];
const cuts=[2.6,5.2,7.5,11.9,15.5,19.1,22.9,23.7,24.1,25.55,27.25,28.5,29.4,32.3,35.4,36.2,37.4,39.6];
function Screen({t}){
 const last=cuts.filter(x=>x<=t).at(-1)||-1;
 const direct=t>=35.4;
 const enter=ease((t-last)/.27);
 let page;
 if(t<2.6||(t>=19.1&&t<22.9)||(direct&&t<36.2))page=<Home direct={direct} t={t}/>;
 else if(t<5.2||(t>=22.9&&t<23.7))page=<Feed/>;
 else if(t<7.5||(t>=23.7&&t<24.1))page=<Explore/>;
 else if(t<19.1) {
   const idx=t<11.9?0:t<15.5?1:2;
   page=<Sequence from={Math.round(last*30)} layout="none"><Reel index={idx}/></Sequence>
 }
 else if(t<25.55||(t>=37.4&&t<39.6))page=<Lookup direct={direct} t={t-last}/>;
 else if(t<29.4)page=<Profile post={t>=27.25&&t<28.5}/>;
 else if(t<32.3||t>=39.6)page=<Chat t={t-last} direct={direct}/>;
 else if(t<35.4)page=<Story t={t-last}/>;
 else page=<><Img src={staticFile('inbox.png')} style={{width:W,height:H}}/>{box(0,0,W,28,bg)}</>;
 const swipe=(last===11.9||last===15.5);
 return <>
  <div style={pos(0,0,W,H,{transform:swipe?'translateY('+(1-enter)*190+'px)':'scale('+(1-.075*(1-enter))+')',opacity:.68+.32*enter})}>{page}</div>
  {txt(17,9,t<10?'9:41':t<13?'9:42':t<16?'9:43':t<19?'9:44':'9:45',11,700,white,{textShadow:'0 1px 3px #000'})}
  {box(161,9,11,11,'#000',20)}{box(296,11,20,9,'transparent',3,{border:'1px solid white'})}{box(298,13,13,5,white,1)}
  {box(120,674,94,3,'#eee',3)}
  {taps.map(([time,x,y],i)=>{
    const a=clamp((t-time+.13)/.38),r=9+22*ease(a);
    return a>0&&a<1?<div key={i} style={pos(x-r,y-r,2*r,2*r,{borderRadius:90,border:'3px solid #fff',background:'#a6c2ff66',boxShadow:'0 0 0 2px #26296180',opacity:Math.sin(a*Math.PI)})}/>:null
  })}
 </>;
}
const stamp=s=>String(Math.floor(s/60)).padStart(2,'0')+':'+String(Math.floor(s%60)).padStart(2,'0');
function Result({t}){
 const p=ease((t-43.2)/.4);
 return <div style={pos(0,0,540,960,{background:ink,color:white,opacity:p,transform:'translateY('+(1-p)*90+'px)'})}>
  {txt(35,52,'ONE MESSAGE    /    TWO ROUTES',15,700,'#b5baff',{letterSpacing:1})}
  {ava(2,38,124,64)}{txt(121,132,'Leo Chen',23,700)}{txt(121,162,'Still on for seven?',19,500,'#cccfe1')}
  {txt(32,242,'Same message.',57,700,white,display)}
  {txt(32,306,'Seven seconds.',57,700,'#b9c1ff',display)}
  {[
   ['Instagram','04:24',warm,464],['Direct','00:07','#a9b5ff',464*7/264]
  ].map(([label,time,c,len],i)=><div key={i} style={pos(38,437+i*120,464,115,{opacity:ease((t-43.45-i*.28)*3)})}>
   {txt(0,0,label,24,700)}{txt(465,0,time,28,700,white,{...display,transform:'translateX(-100%)'})}
   {box(0,54,464,15,'#343746',15)}{box(0,54,len*ease(t-43.5-i*.31),15,c,15)}
  </div>)}
  <div style={pos(36,701,469,135,{opacity:ease((t-45.8)*3)})}>
   {txt(0,0,'4 minutes',53,700,'#ff8366',display)}
   {txt(2,65,'spent watching Reels alone.',25,500)}
  </div>
  {box(36,847,468,1,'#515362')}
  {txt(36,868,'Scripted example  ·  Includes the Story after sending',15,500,'#c7c9dc')}
  {txt(36,904,'Reels by @keilapachecoeats and @doughj0e',14,500,'#c7c9dc')}
 </div>
}
function Film(){
 const t=useCurrentFrame()/30;
 const direct=t>=35.4,watch=t>=7.5&&t<19.1;
 const [start,headline]=titles.filter(x=>t>=x[0]).at(-1);
 const clock=direct?Math.min(7,t-35.4):t<7.5?t:watch?7.5+240*(t-7.5)/11.6:247.5+t-19.1;
 const scale=1+.046*ease((t-7.5)*3)*(1-ease((t-18.7)*3));
 const accent=direct?blue:'#bd331c';
 return <AbsoluteFill style={{background:ink}}><div style={pos(0,0,540,960,{transform:'scale(2)',transformOrigin:'0 0',overflow:'hidden',fontFamily:'Inter',color:white,background:direct?'#e1e6ff':'#fff0dd'})}>
  {t<43.6&&<>
   {box(28,32,12,12,direct?blue:warm,12)}
   {txt(49,28,direct?'AFTER    /    DIRECT':'BEFORE    /    INSTAGRAM',15,700,ink,{letterSpacing:.5})}
   {txt(510,18,stamp(t>=35.4&&t<42.4?Math.floor(clock):Math.round(clock)),32,700,accent,{...display,transform:'translateX(-100%)',fontVariantNumeric:'tabular-nums'})}
   <div style={pos(14,65,512,115,{...mid,textAlign:'center',...display,color:ink,fontSize:headline.includes('seven')?46:47,lineHeight:1.04,whiteSpace:'pre',opacity:.3+.7*ease((t-start)*6),transform:'translateY('+(1-ease((t-start)*5))*16+'px)'})}>{headline}</div>
   <div style={pos(103,206,W,H,{borderRadius:31,overflow:'hidden',background:bg,boxShadow:'0 0 0 6px #161827,0 0 0 8px #545568,0 18px 32px #14173544',transform:'scale('+scale+')'})}><Screen t={t}/></div>
   {txt(0,924,watch?'FAST FORWARD    /    SCRIPTED TIME':'SCRIPTED EXAMPLE',13,700,watch?accent:ink,{width:540,textAlign:'center',letterSpacing:1.25})}
  </>}
  {t>=43.2&&<Result t={t}/>}
 </div></AbsoluteFill>
}
registerRoot(()=> <Composition id="Direct" component={Film} width={1080} height={1920} fps={30} durationInFrames={1560}/>);
