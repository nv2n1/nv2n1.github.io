---
title: "wasm-tools-mutate(1)"
name: "wasm-tools-mutate"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-mutate/"
description: "wasm-tools mutate – A WebAssembly test case mutator."
---

<p>wasm-tools mutate – A WebAssembly test case mutator.</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools mutate [OPTIONS] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>A WebAssembly test case mutator.</p>
<p>`wasm-mutate` takes in an existing Wasm module and then applies a pseudo-random transformation to it, producing a new, mutated Wasm module. This new, mutated Wasm module can be fed as a test input to your Wasm parser, validator, compiler, or any other Wasm-consuming tool. `wasm-mutate` can serve as a custom mutator for mutation-based fuzzing.</p>
<p>## Example</p>
<p>Perform a random mutation on an existing Wasm module:</p>
<p>$ wasm-mutate ./input.wasm <b>--seed</b> 1234 <b>-o</b> output.wasm</p>
<p>## Exit Codes</p>
<p>* 0: Success</p>
<p>* 1: An unexpected failure occurred.</p>
<p>* 2: Failed to parse or validate the input Wasm module.</p>
<p>* 3: Failed to mutate the Wasm module with the given seed and mutation constraints. (Happens rarely with reasonable constraints; try again with a new seed or loosen your constraints.)</p>
<p>* 4: Ran out of fuel before successfully applying a mutation.</p>
<p>* 5: The input Wasm module uses a Wasm feature or proposal that is not yet supported by `wasm-mutate`.</p>
<p>* 6: Other error.</p> <h3>Arguments:</h3>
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
<p><b>-t</b>, <b>--wat</b></p>
<dl> 
 
<dd>Output the text format of WebAssembly instead of the binary format</dd>
</dl>
<p><b>-s</b>, <b>--seed</b> &lt;SEED&gt;</p>
<dl> 
 
<dd>The RNG seed used to choose which transformation to apply. Given the same input Wasm and same seed, `wasm-mutate` will always generate the same output Wasm</dd> 
 
<dd>[default: 42]</dd>
</dl>
<p><b>--preserve-semantics</b></p>
<dl> 
 
<dd>Only perform semantics-preserving transformations on the Wasm module</dd>
</dl>
<p><b>-f</b>, <b>--fuel</b> &lt;FUEL&gt;</p>
<dl> 
 
<dd>Fuel to control the time of the mutation</dd> 
 
<dd>[default: 18446744073709551615]</dd>
</dl>
<p><b>--reduce</b></p>
<dl> 
 
<dd>Only perform size-reducing transformations on the Wasm module. This allows `wasm-mutate` to be used as a test case reducer</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
