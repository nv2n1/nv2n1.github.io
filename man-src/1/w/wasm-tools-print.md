---
title: "wasm-tools-print(1)"
name: "wasm-tools-print"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-print/"
description: "wasm-tools print – Print the textual form of a WebAssembly binary"
---

<p>wasm-tools print – Print the textual form of a WebAssembly binary</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools print [OPTIONS] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>Print the textual form of a WebAssembly binary</p> <h3>Arguments:</h3>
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
<p><b>-p</b>, <b>--print-offsets</b></p>
<dl> 
 
<dd>Whether or not to print binary offsets intermingled in the text format as comments for debugging</dd>
</dl>
<p><b>--skeleton</b></p>
<dl> 
 
<dd>Indicates that the &quot;skeleton&quot; of a module should be printed.</dd> 
 
<dd>Items such as function bodies, data segments, and element segments are replaced with &quot;...&quot; instead of printing their actual contents.</dd>
</dl>
<p><b>--name-unnamed</b></p>
<dl> 
 
<dd>Ensure all wasm items have `$`-based names, even if they don't have an entry in the `name` section.</dd> 
 
<dd>This option, when enabled, will synthesize names for any item which doesn't previously have a name.</dd>
</dl>
<p><b>-f</b>, <b>--fold-instructions</b></p>
<dl> 
 
<dd>Print instructions in the folded format</dd>
</dl>
<p><b>--print-operand-stack</b></p>
<dl> 
 
<dd>Print the contents of the operand stack within function bodies</dd>
</dl>
<p><b>--indent-text</b> &lt;INDENT_TEXT&gt;</p>
<dl> 
 
<dd>The string to use when indenting</dd>
</dl>
<p><b>--indent</b> &lt;INDENT&gt;</p>
<dl> 
 
<dd>Number of spaces used for indentation, has lower priority than `--indent-text`</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
