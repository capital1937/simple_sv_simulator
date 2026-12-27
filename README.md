# SystemVerilog simulator in the browser

Compile, simulate and debug Verilog/SystemVerilog in a single web page. It works offline.
It runs [Icarus Verilog](https://github.com/steveicarus/iverilog) 12, compiled to WebAssembly by
[iverilog-wasm](https://github.com/aimarket/iverilog-wasm).

## Use it
Open `index.html` in a recent Chrome, Edge or Firefox. Load or paste a design and a testbench, then press **Run simulation**.

- Click the waveform for cursor A, Shift-click or right-click for cursor B
- Signal values appear below each line of code
- Reorder, hide and group signals; save and load the layout as `waves.json`
- Set colour and number format for all or selected signals
- Download the VCD

## Limits
No UVM or covergroups, and only partial SystemVerilog. Memories are not shown in the waveform by default.
Values in the code are matched by name with simple text patterns, not a full Verilog parser.

## Rebuild
    npm install
    python3 build.py

Edit the page in `src/page.html`; `index.html` is generated.
To rebuild the WebAssembly itself, see `build/` in the iverilog-wasm source archive in `third_party/`.

## Licence
GPL-2.0-or-later. See `LICENSE` and `NOTICE`.
