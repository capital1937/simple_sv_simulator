import {createIcarus} from './icarus.js';
window.loadIcarus = () => {
  const names=['ivlpp.wasm','ivl.wasm','vvp.wasm','ivlpp.js','ivl.js','vvp.js','vvp.conf','include/constants.vams','include/disciplines.vams'];
  return createIcarus({
    assets: Object.fromEntries(names.map(n=>[n,n])),
    read: async n => { const bin=Uint8Array.from(atob(window.ASSETS[n]),c=>c.charCodeAt(0));
      return new Uint8Array(await new Response(new Blob([bin]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); },
    spawn: () => {
      try {
        const w=new Worker(URL.createObjectURL(new Blob(['('+window.engine+')(self)'],{type:'text/javascript'})));
        return { post:m=>w.postMessage(m), onMessage:cb=>{w.onmessage=e=>cb(e.data)},
          onError:cb=>{w.onerror=e=>{e.preventDefault();cb(new Error(e.message||'The background worker failed to start.'))}},
          terminate:()=>w.terminate() };
      } catch (err) {  // workers blocked (e.g. preview windows): run on the page itself
        let cb;
        const me={location, INLINE:true, postMessage:m=>setTimeout(()=>cb(m)),
          guard:imports=>{const end=Date.now()+(window.limitMs||Infinity); for(const mod of Object.values(imports)) for(const [k,f] of Object.entries(mod)) if(typeof f==='function')
            mod[k]=(...a)=>{ if(Date.now()>end) throw new Error('Stopped at your time limit. Check that the testbench reaches $finish.'); return f(...a); };}};
        window.engine(me);
        return { post:m=>setTimeout(()=>me.onmessage({data:m}),50), onMessage:f=>{cb=f}, onError:()=>{}, terminate:()=>{} };
      }
    }
  });
};
