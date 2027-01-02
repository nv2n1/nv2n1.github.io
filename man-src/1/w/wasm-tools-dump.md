---
title: "wasm-tools-dump(1)"
name: "wasm-tools-dump"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-dump/"
description: "wasm-tools dump – Debugging utility to dump information about a wasm binary."
---

<p>wasm-tools dump – Debugging utility to dump information about a wasm binary.</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools dump [OPTIONS] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>Debugging utility to dump information about a wasm binary.</p>
<p>This can be useful to figure out precisely how each byte of a wasm binary is classified or where particular constructs are at particular offsets.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[INPUT]</dd> 
 
<dd>Input file to process.</dd> 
 
<dd>If not provided or if this is `-` then stdin is read entirely and processed. Note that for most subcommands this input can either be a binary `*.wasm` file or a textual format `*.wat` file.</dd>
</dl> <h2>OPTIONS</h2>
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
