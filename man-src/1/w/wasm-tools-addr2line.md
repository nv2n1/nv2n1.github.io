---
title: "wasm-tools-addr2line(1)"
name: "wasm-tools-addr2line"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-addr2line/"
description: "wasm-tools addr2line – Translate a WebAssembly address to a filename and line number using DWARF debugging information."
---

<p>wasm-tools addr2line – Translate a WebAssembly address to a filename and line number using DWARF debugging information.</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools addr2line [OPTIONS] [INPUT] [ADDRESSES]...</code></pre><h2>DESCRIPTION</h2>
<p>Translate a WebAssembly address to a filename and line number using DWARF debugging information.</p>
<p>WebAssembly binaries compiled with Clang can have DWARF debug information inserted into them to map from WebAssembly instruction offsets to original filenames and line numbers. For example when compiling C the `-g` argument can be used or when compiling Rust the `-Cdebuginfo=1` argument can be used (or the default `dev` profile for Cargo). This subcommand will parse the DWARF debugging information and translate a list of addresses to their original filenames and line numbers.</p>
<p>Each address may have multiple lines printed for it indicating that the address is an inlined function into another function. Frames are printed innermost or youngest first.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[INPUT]</dd> 
 
<dd>Input file to process.</dd> 
 
<dd>If not provided or if this is `-` then stdin is read entirely and processed. Note that for most subcommands this input can either be a binary `*.wasm` file or a textual format `*.wat` file.</dd> 
 
<dd>[ADDRESSES]...</dd> 
 
<dd>Addresses to convert to filenames and line numbers.</dd> 
 
<dd>Arguments can be specified as either `0x...` or `@...` in hexadecimal or are otherwise parsed as a base-10 address. Addresses should be relative to the beginning of the module unless `--code-section-relative` is passed in which case they should be relative to the beginning of the contents of the code section.</dd>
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
<p><b>--code-section-relative</b></p>
<dl> 
 
<dd>Indicates that addresses are code-section-relative instead of offsets from the beginning of the module</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
