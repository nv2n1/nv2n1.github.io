---
title: "wasm-tools-shrink(1)"
name: "wasm-tools-shrink"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-shrink/"
description: "wasm-tools shrink – Shrink a Wasm file while maintaining a property of interest (such as triggering a compiler bug)."
---

<p>wasm-tools shrink – Shrink a Wasm file while maintaining a property of interest (such as triggering a compiler bug).</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools shrink [OPTIONS] &lt;PREDICATE&gt; [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>Shrink a Wasm file while maintaining a property of interest (such as triggering a compiler bug).</p>
<p>## Example</p>
<p>Given that</p>
<p>* `crasher.wasm` is a Wasm file that triggers a crash in your Wasm compiler when you try to compile it, and</p>
<p>* `compile.sh` is a script that exits with code zero if its first command-line argument triggers a crash in your Wasm compiler, and exits with a non-zero code otherwise.</p>
<p>then you can shrink `crasher.wasm` into a smaller Wasm file that still triggers the crash and save it at `shrunken.wasm` with the following command:</p>
<p>$ wasm-shrink compile.sh crasher.wasm <b>-o</b> shrunken.wasm</p> <h3>Arguments:</h3>
<dl> 
 
<dd>&lt;PREDICATE&gt;</dd> 
 
<dd>The interestingness predicate script</dd> 
 
<dd>[INPUT]</dd> 
 
<dd>Input file to process.</dd> 
 
<dd>If not provided or if this is `-` then stdin is read entirely and processed. Note that for most subcommands this input can either be a binary `*.wasm` file or a textual format `*.wat` file.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--attempts</b> &lt;ATTEMPTS&gt;</p>
<dl> 
 
<dd>The number of shrink attempts to try before considering a Wasm module as small as it will ever get</dd> 
 
<dd>[default: 1000]</dd>
</dl>
<p><b>--allow-empty</b></p>
<dl> 
 
<dd>Allow shrinking the input down to an empty Wasm module.</dd> 
 
<dd>This is usually not desired and typically reflects a bug in the predicate script.</dd>
</dl>
<p><b>-s</b>, <b>--seed</b> &lt;SEED&gt;</p>
<dl> 
 
<dd>The RNG seed for choosing which size-reducing mutation to attempt next</dd> 
 
<dd>[default: 42]</dd>
</dl>
<p><b>--generate-dwarf</b> &lt;lines|full&gt;</p>
<dl> 
 
<dd>Optionally generate DWARF debugging information from WebAssembly text files.</dd> 
 
<dd>When the input to this command is a WebAssembly text file, such as `*.wat`, then this option will instruct the text parser to insert DWARF debugging information to map binary locations back to the original source locations in the input `*.wat` file. This option has no effect if the `INPUT` argument is already a WebAssembly binary or if the text format uses `(module binary ...)`.</dd>
</dl>
<p><b>-g</b></p>
<dl> 
 
<dd>Shorthand for `--generate-dwarf full`</dd>
</dl>
<p><b>-o</b>, <b>--output</b> &lt;OUTPUT&gt;</p>
<dl> 
 
<dd>Where to place output.</dd> 
 
<dd>If not provided then stdout is used.</dd>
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
