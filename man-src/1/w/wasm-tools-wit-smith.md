---
title: "wasm-tools-wit-smith(1)"
name: "wasm-tools-wit-smith"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-wit-smith/"
description: "wasm-tools wit-smith – A WIT test case generator."
---

<p>wasm-tools wit-smith – A WIT test case generator.</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools wit-smith [OPTIONS] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>A WIT test case generator.</p>
<p>Given an arbitrary input seed, `wit-smith` generates a valid WIT package set encoded as a WebAssembly component. The input seed is interpreted as a series of predetermined choices through a decision tree. Given the same input seed, `wit-smith` will always generate the same output WebAssembly component; it is deterministic. This tool is suitable for taking fuzz-generated input to generate a wide array of WIT documents.</p>
<p>## Example</p>
<p>Generate a WIT document from 100 bytes of random data:</p>
<p>$ head <b>-c</b> 100 <i>/dev/urandom</i> | wasm-tools wit-smith <b>-t</b></p> <h3>Arguments:</h3>
<dl> 
 
<dd>[INPUT]</dd> 
 
<dd>The arbitrary input seed.</dd> 
 
<dd>`stdin` is used if this argument is not supplied.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-o</b>, <b>--output</b> &lt;OUTPUT&gt;</p>
<dl> 
 
<dd>Where to place output.</dd> 
 
<dd>If not provided then stdout is used.</dd>
</dl>
<p><b>-t</b>, <b>--wat</b></p>
<dl> 
 
<dd>Output the text format of WebAssembly instead of the binary format</dd>
</dl>
<p><b>--max-packages</b> &lt;MAX_PACKAGES&gt;</p>
<dl> 
 
<dd>[default: 10]</dd>
</dl>
<p><b>--max-type-size</b> &lt;MAX_TYPE_SIZE&gt;</p>
<dl> 
 
<dd>[default: 100]</dd>
</dl>
<p><b>--max-interface-items</b> &lt;MAX_INTERFACE_ITEMS&gt;</p>
<dl> 
 
<dd>[default: 10]</dd>
</dl>
<p><b>--max-world-items</b> &lt;MAX_WORLD_ITEMS&gt;</p>
<dl> 
 
<dd>[default: 10]</dd>
</dl>
<p><b>--max-pkg-items</b> &lt;MAX_PKG_ITEMS&gt;</p>
<dl> 
 
<dd>[default: 10]</dd>
</dl>
<p><b>--max-type-parts</b> &lt;MAX_TYPE_PARTS&gt;</p>
<dl> 
 
<dd>[default: 10]</dd>
</dl>
<p><b>--max-files-per-package</b> &lt;MAX_FILES_PER_PACKAGE&gt;</p>
<dl> 
 
<dd>[default: 10]</dd>
</dl>
<p><b>--max-resource-items</b> &lt;MAX_RESOURCE_ITEMS&gt;</p>
<dl> 
 
<dd>[default: 10]</dd>
</dl>
<p><b>--arbitrary-config</b></p>
<dl> 
 
<dd>Indicates that &quot;arbitrary configuration&quot; should be used meaning that the input seed is first used to generate the configuration and then afterwards the rest of the seed is used to generate the document</dd>
</dl>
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
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
