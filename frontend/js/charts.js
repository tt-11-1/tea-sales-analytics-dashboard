/** 霸王茶姬销量数据分析 - ECharts 图表 */
const purple="#7c3aed", orange="#f97316";
const palette=["#7c3aed","#f97316","#06b6d4","#10b981","#f43f5e","#8b5cf6","#eab308","#ec4899","#14b8a6","#6366f1"];
const instances=[];
function fmt(n){return n==null?"--":Number(n).toLocaleString("zh-CN");}
function chart(id,option){const c=echarts.init(document.getElementById(id));c.setOption(option);instances.push(c);}
const grid={left:60,right:35,bottom:45,top:45};
const staticMode=Boolean(window.STATIC_MODE)||location.hostname.endsWith("github.io")||location.protocol==="file:";
function load(name){return fetch(staticMode?`./data/${name}.json`:`/api/${name}`).then(r=>{
  if(!r.ok) throw new Error(`数据加载失败: ${r.status}`);
  return r.json();
});}

load("summary").then(d=>{
  document.querySelector("#kpi-qty .kpi-value").textContent=fmt(d.total_qty);
  document.querySelector("#kpi-rev .kpi-value").textContent=fmt(d.total_revenue);
  document.querySelector("#kpi-records .kpi-value").textContent=fmt(d.total_records);
  document.querySelector("#kpi-member .kpi-value").textContent=d.avg_member?.toFixed(1)+"%";
});
load("monthly").then(d=>chart("chart-monthly",{tooltip:{trigger:"axis"},legend:{data:["销量(杯)","营收(元)"]},grid:{...grid,right:65},xAxis:{type:"category",data:d.map(r=>r.month)},yAxis:[{type:"value",name:"销量"},{type:"value",name:"营收"}],series:[{name:"销量(杯)",type:"line",data:d.map(r=>r.qty),smooth:true,itemStyle:{color:purple},areaStyle:{color:"rgba(124,58,237,.1)"}},{name:"营收(元)",type:"bar",yAxisIndex:1,data:d.map(r=>r.revenue),itemStyle:{color:orange},barWidth:22}]}));
load("product_rank").then(d=>chart("chart-product",{tooltip:{trigger:"axis"},grid:{left:105,right:55,top:15,bottom:25},xAxis:{type:"value"},yAxis:{type:"category",data:d.map(r=>r.product).reverse()},series:[{type:"bar",data:d.map(r=>r.qty).reverse(),itemStyle:{color:purple,borderRadius:[0,5,5,0]},label:{show:true,position:"right"}}]}));
load("city_rank").then(d=>chart("chart-city",{tooltip:{trigger:"axis"},grid:{left:55,right:30,top:15,bottom:55},xAxis:{type:"category",data:d.map(r=>r.city),axisLabel:{rotate:40}},yAxis:{type:"value"},series:[{type:"bar",data:d.map(r=>r.revenue),itemStyle:{color:orange,borderRadius:[5,5,0,0]}}]}));
load("season").then(d=>chart("chart-season",{tooltip:{trigger:"item"},legend:{bottom:0},series:[{type:"pie",radius:["42%","70%"],center:["50%","45%"],data:d.map((r,i)=>({name:r.season,value:r.revenue,itemStyle:{color:palette[i]}})),label:{formatter:"{b}\n{d}%"}}]}));
load("weather").then(d=>chart("chart-weather",{tooltip:{trigger:"axis"},grid,xAxis:{type:"category",data:d.map(r=>r.weather)},yAxis:{type:"value"},series:[{type:"bar",data:d.map(r=>r.avg_qty),itemStyle:{color:"#06b6d4",borderRadius:[5,5,0,0]},label:{show:true,position:"top"}}]}));
load("campaign").then(d=>chart("chart-campaign",{tooltip:{trigger:"item"},legend:{type:"scroll",bottom:0},series:[{type:"pie",radius:"66%",center:["50%","44%"],data:d.map((r,i)=>({name:r.campaign,value:r.revenue,itemStyle:{color:palette[i%palette.length]}})),label:{formatter:"{b}\n{d}%"}}]}));
load("discount").then(d=>chart("chart-discount",{tooltip:{trigger:"axis"},grid,xAxis:{type:"category",data:d.map(r=>r.discount_level)},yAxis:{type:"value"},series:[{type:"bar",data:d.map(r=>r.revenue),itemStyle:{color:purple,borderRadius:[6,6,0,0]},label:{show:true,position:"top",formatter:p=>fmt(p.value)}}]}));
window.addEventListener("resize",()=>instances.forEach(c=>c.resize()));
