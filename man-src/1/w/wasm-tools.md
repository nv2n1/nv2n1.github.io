---
title: "wasm-tools(1)"
name: "wasm-tools"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools/"
description: "wasm-tools – Usage: wasm-tools <COMMAND>"
---

<p>wasm-tools – Usage: wasm-tools &lt;COMMAND&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools &lt;COMMAND&gt;</code></pre><h2>DESCRIPTION</h2> <h3>Commands:</h3>
<dl> 
<dt>parse</dt> 
<dd>Parse the WebAssembly text format</dd> 
<dt>validate</dt> 
<dd>Validate a WebAssembly binary</dd> 
<dt>print</dt> 
<dd>Print the textual form of a WebAssembly binary</dd> 
<dt>smith</dt> 
<dd>A WebAssembly test case generator</dd> 
<dt>shrink</dt> 
<dd>Shrink a Wasm file while maintaining a property of interest (such as triggering a compiler bug)</dd> 
<dt>mutate</dt> 
<dd>A WebAssembly test case mutator</dd> 
<dt>dump</dt> 
<dd>Debugging utility to dump information about a wasm binary</dd> 
<dt>objdump</dt> 
<dd>Dumps information about sections in a WebAssembly file</dd> 
<dt>strip</dt> 
<dd>Removes custom sections from an input WebAssembly file</dd> 
<dt>compose</dt> 
<dd>WebAssembly component composer</dd> 
<dt>demangle</dt> 
<dd>Demangle Rust and C++ symbol names in the `name` section</dd> 
<dt>component</dt> 
<dd>WebAssembly wit-based component tooling</dd> 
<dt>metadata</dt> 
<dd>Manipulate metadata (module name, producers) to a WebAssembly file</dd> 
<dt>wit-smith</dt> 
<dd>A WIT test case generator</dd> 
<dt>addr2line</dt> 
<dd>Translate a WebAssembly address to a filename and line number using DWARF debugging information</dd> 
<dt>completion</dt> 
<dd>Generate shell completion scripts for this CLI</dd> 
<dt>json-from-wast</dt> 
<dd>Convert a `*.wast` WebAssembly spec test into a `*.json` file and `*.wasm` files</dd> 
<dt>wast</dt> 
<dd>A subcommand to test `*.wast` files short of executing WebAssembly code</dd> 
<dt>help</dt> 
<dd>Print this message or the help of the given subcommand(s)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl>
