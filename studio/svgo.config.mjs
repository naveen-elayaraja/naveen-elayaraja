export default { multipass:false, js2svg:{pretty:false}, plugins:[
  {name:'convertPathData',params:{floatPrecision:2,transformPrecision:5,straightCurves:false,lineShorthands:true,curveSmoothShorthands:true,noSpaceAfterFlags:false,forceAbsolutePath:false}},
  {name:'cleanupNumericValues',params:{floatPrecision:2}} ] }
