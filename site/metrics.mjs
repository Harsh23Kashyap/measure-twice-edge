export function measurement(cap,actual,elapsed,power){
 for(const n of [cap,actual,elapsed,power])if(typeof n!=='number'||!Number.isFinite(n))throw Error('Use finite numeric inputs.');
 if(!Number.isInteger(cap)||cap<=0||!Number.isInteger(actual)||actual<0||actual>cap||elapsed<=0||power<0)throw Error('Check token counts, elapsed time and power.');
 return {capRate:cap/elapsed,actualRate:actual/elapsed,overstatement:actual?cap/actual:null,energyJToken:actual?power*elapsed/actual:null};
}
export function sourceMetrics(row,unit){if(!['s','ms'].includes(unit))throw Error('Unknown time unit');return {ttft:row.ttft_source_s*(unit==='ms'?1000:1),ttftUnit:unit,energy:row.power_w*row.elapsed_s/row.token_field,capRate:row.token_field/row.elapsed_s};}
