---
title: "wasm-tools-validate(1)"
name: "wasm-tools-validate"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-validate/"
description: "wasm-tools validate – Validate a WebAssembly binary"
---

<p>wasm-tools validate – Validate a WebAssembly binary</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools validate [OPTIONS] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>Validate a WebAssembly binary</p>
<p>This subcommand will validate a WebAssembly binary to determine if it's valid or not. This implements the validation algorithm of the WebAssembly specification. The process will exit with 0 and no output if the binary is valid, or nonzero and an error message on stderr if the binary is not valid.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[INPUT]</dd> 
 
<dd>Input file to process.</dd> 
 
<dd>If not provided or if this is `-` then stdin is read entirely and processed. Note that for most subcommands this input can either be a binary `*.wasm` file or a textual format `*.wat` file.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--features</b> &lt;FEATURES&gt;</p>
<dl> 
 
<dd>Comma-separated list of WebAssembly features to enable during validation.</dd> 
 
<dd>If a &quot;-&quot; character is present in front of a feature it will disable that feature. For example &quot;-simd&quot; will disable the simd proposal.</dd> 
 
<dd>The placeholder &quot;all&quot; can be used to enable all wasm features and the term &quot;-all&quot; can be used to disable all features.</dd> 
 
<dd>The default set of features enabled are all WebAssembly proposals that are at phase 4 or after. This means that the default set of features accepted are relatively bleeding edge. Versions of the WebAssembly specification can also be selected. The &quot;wasm1&quot; or &quot;mvp&quot; feature can select the original WebAssembly specification and &quot;wasm2&quot; can be used to select the 2.0 version.</dd> 
 
<dd>Available feature options can be found in the wasmparser crate: &lt;https://github.com/bytecodealliance/wasm-tools/blob/main/crates/wasmparser/src/features.rs&gt;</dd>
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
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Validate `foo.wasm` with the default Wasm feature proposals. $ wasm-tools validate foo.wasm</dd> 
 
<dd># Validate `foo.wasm` with more verbose output $ wasm-tools validate -vv foo.wasm</dd> 
 
<dd># Validate `fancy.wasm` with all Wasm feature proposals enabled. $ wasm-tools validate --features all fancy.wasm</dd> 
 
<dd># Validate `mvp.wasm` with the original wasm feature set enabled. $ wasm-tools validate --features=wasm1 mvp.wasm $ wasm-tools validate --features=mvp mvp.wasm</dd>
</dl>
