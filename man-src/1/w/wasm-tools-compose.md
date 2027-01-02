---
title: "wasm-tools-compose(1)"
name: "wasm-tools-compose"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-compose/"
description: "wasm-tools compose – WebAssembly component composer."
---

<p>wasm-tools compose – WebAssembly component composer.</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools compose [OPTIONS] &lt;COMPONENT&gt;</code></pre><h2>DESCRIPTION</h2>
<p>WebAssembly component composer.</p>
<p>A tool for composing WebAssembly components together.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>&lt;COMPONENT&gt;</dd> 
 
<dd>The path to the root component to compose</dd>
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
<p><b>-c</b>, <b>--config</b> &lt;CONFIG&gt;</p>
<dl> 
 
<dd>The path to the configuration file to use</dd>
</dl>
<p><b>-d</b>, <b>--definitions</b> &lt;DEFS&gt;</p>
<dl> 
 
<dd>Definition components whose exports define import dependencies to fulfill from</dd>
</dl>
<p><b>-p</b>, <b>--search-path</b> &lt;PATH&gt;</p>
<dl> 
 
<dd>A path to search for imports</dd>
</dl>
<p><b>--skip-validation</b></p>
<dl> 
 
<dd>Skip validation of the composed output component</dd>
</dl>
<p><b>--no-imports</b></p>
<dl> 
 
<dd>Do not allow instance imports in the composed output component</dd>
</dl>
<p><b>-t</b>, <b>--wat</b></p>
<dl> 
 
<dd>Output the text format of WebAssembly instead of the binary format</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
 
<dd>Print version</dd>
</dl>
