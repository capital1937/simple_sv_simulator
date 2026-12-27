#!/usr/bin/env python3
"""Rebuild index.html.  Needs Python 3 and Node 20+:  npm install && python3 build.py"""
import base64, gzip, shutil, subprocess, pathlib
root = pathlib.Path(__file__).resolve().parent
pkg, tmp = root / 'node_modules/iverilog-wasm', root / '.build'
shutil.rmtree(tmp, ignore_errors=True)
shutil.copytree(pkg / 'dist', tmp / 'dist'); shutil.copytree(pkg / 'wasm', tmp / 'wasm')
shutil.copy(root / 'src/engine.js', tmp / 'dist/engine.js')
shutil.copy(root / 'src/loader.js', tmp / 'dist/m.js')
tools = ['ivlpp', 'ivl', 'vvp']
(tmp / 'dist/w.js').write_text("".join(f"import {t} from '../wasm/{t}.js';\n" for t in tools)
    + "self.GLUE={ivlpp,ivl,vvp};\nimport './worker-browser.js';\n", encoding='utf-8')

def bundle(name):
    cmd = [shutil.which('npx'), 'esbuild', str(tmp / 'dist' / name), '--bundle', '--minify', '--format=iife',
           '--platform=browser', '--external:module', '--external:fs', '--external:path', '--external:url',
           '--define:import.meta.url="https://local.invalid/x.js"', '--supported:top-level-await=true']
    out = subprocess.run(cmd, cwd=root, capture_output=True, encoding='utf-8', check=True).stdout
    return out.replace('</script', '<\\/script')

files = ['ivlpp.wasm', 'ivl.wasm', 'vvp.wasm', 'vvp.conf', 'include/constants.vams', 'include/disciplines.vams']
assets = ",".join(f'"{f}":"{base64.b64encode(gzip.compress((tmp / "wasm" / f).read_bytes(), 9, mtime=0)).decode()}"' for f in files)
embed = ("<!-- Embeds iverilog-wasm 12.0.0-rc.1 and Icarus Verilog v12_0; engine.js modified 2026-12-27. -->\n"
         "<script>window.ASSETS={" + assets + "}</script>\n"
         "<script>window.engine=function(self){" + bundle('w.js') + "}</script>\n"
         "<script>" + bundle('m.js') + "</script>")
page = (root / 'src/page.html').read_text(encoding='utf-8')
(root / 'index.html').write_text(page.replace('<!--EMBED-->', embed), encoding='utf-8')
shutil.rmtree(tmp)
print('Wrote index.html')
