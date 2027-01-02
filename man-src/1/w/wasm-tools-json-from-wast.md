---
title: "wasm-tools-json-from-wast(1)"
name: "wasm-tools-json-from-wast"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-json-from-wast/"
description: "wasm-tools json-from-wast – Convert a `*.wast` WebAssembly spec test into a `*.json` file and `*.wasm` files."
---

<p>wasm-tools json-from-wast – Convert a `*.wast` WebAssembly spec test into a `*.json` file and `*.wasm` files.</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools json-from-wast [OPTIONS] &lt;WAST&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Convert a `*.wast` WebAssembly spec test into a `*.json` file and `*.wasm` files.</p>
<p>This subcommand will parse a wasm spec test, in the `*.wast` format, and then emit both a JSON file and a number of auxiliary modules. This can perform all the parsing for various implementations of the wasm text format while deferring the actual processing of all commands.</p>
<p>This subcommand is modelled after WABT's `wast2json` tool, found at &lt;https://github.com/WebAssembly/wabt&gt;. More documentation of the format can be found at &lt;https://github.com/WebAssembly/wabt/blob/main/docs/wast2json.md&gt;.</p>
<p>Note that this subcommand does not output precisely the same output as `wast2json`, but there should be no major discrepancies.</p>
<p>This will also emit a number of `*.wasm` and `*.wat` files in the current directory (or in `--wasm-dir`) which the JSON will reference. This command will print the JSON to stdout unless the `-o` flag is given.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>&lt;WAST&gt;</dd> 
 
<dd>Input `*.wast` file that will be parsed and converted to JSON</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--verbose</b>...</p>
<dl> 
 
<dd>Use verbose output (<b>-v</b> info, <b>-vv</b> debug, <b>-vvv</b> trace)</dd>
</dl>
<p><b>--color</b> &lt;COLOR&gt;</p>
<dl> 
 
<dd>Configuration over whether terminal colors are used in output.</dd> 
 
<dd>Supports one of `auto|never|always|always-ansi`. The default is to detect what to do based on the terminal environment, for example by using `isatty`.</dd> 
 
<dd>[default: auto]</dd>
</dl>
<p><b>-o</b>, <b>--output</b> &lt;OUTPUT&gt;</p>
<dl> 
 
<dd>Where to place output.</dd> 
 
<dd>If not provided then stdout is used.</dd>
</dl>
<p><b>--wasm-dir</b> &lt;WASM_DIR&gt;</p>
<dl> 
 
<dd>Where to place binary and text WebAssembly files referenced by tests.</dd> 
 
<dd>Defaults to the current directory.</dd>
</dl>
<p><b>--pretty</b></p>
<dl> 
 
<dd>Output pretty-printed JSON instead of compact json</dd>
</dl>
<p><b>--allow-confusing-unicode</b> &lt;true|false&gt;</p>
<dl> 
 
<dd>Controls the &quot;allow confusing unicode&quot; option which will reject parsing files that have unusual characters.</dd> 
 
<dd>This is defaulted to `true` to enable parsing all upstream spec tests but can be disabled if desired too.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
