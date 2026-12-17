const {bundle}=require('@remotion/bundler');
const {selectComposition,renderMedia}=require('@remotion/renderer');
const path=require('path');
(async()=>{
 const n=Number(process.argv[2]);
 const url=await bundle({entryPoint:path.resolve('film.jsx')});
 const composition=await selectComposition({serveUrl:url,id:'Direct'});
 const frameRange=n<0?[230,244]:[n*390,(n+1)*390-1];
 console.log(frameRange);
 await renderMedia({composition,serveUrl:url,codec:'h264',crf:15,pixelFormat:'yuv420p',colorSpace:'bt709',imageFormat:'png',frameRange,concurrency:2,muted:true,
   outputLocation:path.resolve('part'+n+'.mp4'),onProgress:({renderedFrames})=>{if(renderedFrames%60===1)console.log(renderedFrames)}});
})().catch(err=>{console.error(err);process.exit(1)});
