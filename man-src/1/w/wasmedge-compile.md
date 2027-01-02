---
title: "wasmedge-compile(1)"
name: "wasmedge-compile"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasmedge-compile/"
description: "wasmedge-compile – AOT compiler for WasmEdge"
---

<p><b>wasmedge-compile</b> - AOT compiler for WasmEdge</p> <h2>SYNOPSIS</h2>
<pre><code>wasmedge compile [OPTIONS] [--] WASM_OR_SO [ARG ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>wasmedge compile</b> subcommand compiles WebAssembly into native machine code, i.e. it is an Ahead-of-Time (AOT) compiler.</p>
<p>For pure WebAssembly, the <b>wasmedge</b>(1) program (or the equivalent <b>wasmedge run</b> subcommand) will execute the WebAssembly code in interpreter mode. However, after compiling it with the <b>wasmedge compile</b> AOT compiler, the <b>wasmedge</b> subcommand can execute the WASM in AOT mode, with substantial performance improvements.</p>
<p><b>wasmedge compile</b> was previously known as <b>wasmedgec</b>.</p> <h2>OPTIONS</h2> <h3>Generic program information</h3>
<dl> 
<dt>-h, --help</dt> 
<dd>Show the help messages. Will ignore other arguments below.</dd> 
<dt>-v, --version</dt> 
<dd>Show the version information. Will ignore other arguments below.</dd>
</dl> <h3>Basic options</h3>
<dl> 
<dt>--dump</dt> 
<dd>Dump the LLVM IR to wasm.ll and wasm-opt.ll.</dd> 
<dt>--interruptible</dt> 
<dd>Generate a binary that supports interruptible execution.</dd> 
<dt>--generic-binary</dt> 
<dd>Generate a generic binary of the current host CPU architecture.</dd> 
<dt>--optimize</dt> 
<dd>Use --optimize LEVEL to set the optimization level. The LEVEL should be one of 0, 1, 2, 3, s, or z. The default value will be 2, which means O2.</dd>
</dl> <h3>Statistics information</h3>
<dl> 
<dt>--enable-time-measuring</dt> 
<dd>Enable generating code for counting time during execution.</dd> 
<dt>--enable-gas-measuring</dt> 
<dd>Enable generating code for counting gas burned during execution.</dd> 
<dt>--enable-instruction-count</dt> 
<dd>Enable generating code for counting WebAssembly instructions executed.</dd> 
<dt>--enable-all-statistics</dt> 
<dd>Enable generating code for all statistics options include instruction counting, gas measuring, and execution time.</dd>
</dl> <h3>WebAssembly proposals</h3>
<dl> 
<dt>--disable-import-export-mut-globals</dt> 
<dd>Disable Import/Export of mutable globals proposal.</dd> 
<dt>--disable-non-trap-float-to-int</dt> 
<dd>Disable Non-trapping float-to-int conversions proposal.</dd> 
<dt>--disable-sign-extension-operators</dt> 
<dd>Disable Sign-extension operators proposal.</dd> 
<dt>--disable-multi-value</dt> 
<dd>Disable Multi-value proposal.</dd> 
<dt>--disable-bulk-memory</dt> 
<dd>Disable Bulk memory operations proposal.</dd> 
<dt>--disable-reference-types</dt> 
<dd>Disable Reference types proposal.</dd> 
<dt>--disable-simd</dt> 
<dd>Disable SIMD proposal.</dd> 
<dt>--enable-multi-memory</dt> 
<dd>Enable Multiple memories proposal.</dd> 
<dt>--enable-tail-call</dt> 
<dd>Enable Tail-call proposal.</dd> 
<dt>--enable-extended-const</dt> 
<dd>Enable Extended-const proposal.</dd> 
<dt>--enable-threads</dt> 
<dd>Enable Threads proposal.</dd> 
<dt>--enable-all</dt> 
<dd>Enable all features.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Assuming a WebAssembly program placed under the file fibonacci.wasm, set up so to export a fib() function and accepting a single i32 integer as the input parameter, one can execute the following:</p>

<pre>$ wasmedge compile fibonacci.wasm fibonacci_aot.wasm
$ time wasmedge --reactor fibonacci_aot.wasm fib 30
</pre>
<p>The execution should be much faster compared to interpreter mode:</p>

<pre>time wasmedge --reactor fibonacci.wasm fib 30
</pre> <h2>AUTHOR</h2>
<p>Copyright © 2019-2022 Second State INC. Licensed under the Apache License, Version 2.0.</p> <h2>SEE ALSO</h2> <h3>Regular manual pages</h3>
<p><b>wasmedge</b>(1)</p> <h3>Full documentation</h3>
<p>A <a href="https://wasmedge.org/docs/">complete manual of WasmEdge</a> can be found online.</p>
