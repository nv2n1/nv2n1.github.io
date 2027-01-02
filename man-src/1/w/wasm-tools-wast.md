---
title: "wasm-tools-wast(1)"
name: "wasm-tools-wast"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-wast/"
description: "wasm-tools wast – A subcommand to test `*.wast` files short of executing WebAssembly code."
---

<p>wasm-tools wast – A subcommand to test `*.wast` files short of executing WebAssembly code.</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools wast [OPTIONS] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>A subcommand to test `*.wast` files short of executing WebAssembly code.</p>
<p>This subcommand can be used to validate the `*.wast` test format used by the WebAssembly spec interpreter. This command takes a single test case as input and it will validate as much as it can about it including:</p>
<p>* The syntax of the test is valid. * Modules that are declared to be valid are indeed valid. * Modules that are declared to be invalid are indeed invalid.</p>
<p>This subcommand does not actually execute any WebAssembly code, so the `*.wast` test is not guaranteed to pass in a real runtime if passed to a runtime. This can be used as a quick check to double-check that a file is almost all valid, however.</p>
<p>The `wasm-tools` project itself also heavily relies on this subcommand for internal testing, so many tests for `wasm-tools` use this subcommand as a way to write tests.</p> <h3>Arguments:</h3>
<dl> 
 
<dd>[INPUT]</dd> 
 
<dd>Input file to process.</dd> 
 
<dd>If not provided or if this is `-` then stdin is read entirely and processed.</dd>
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
<p><b>--ignore-error-messages</b></p>
<dl> 
 
<dd>Whether to ignore the error message expectation in `(assert_invalid ..)` directives.</dd> 
 
<dd>When enabled this will only assert that modules produce an error, not that the error produced by wasm-tools matches that written in the test itself.</dd>
</dl>
<p><b>-f</b>, <b>--features</b> &lt;FEATURES&gt;</p>
<dl> 
 
<dd>Comma-separated list of WebAssembly features to enable during validation.</dd> 
 
<dd>If a &quot;-&quot; character is present in front of a feature it will disable that feature. For example &quot;-simd&quot; will disable the simd proposal.</dd> 
 
<dd>The placeholder &quot;all&quot; can be used to enable all wasm features and the term &quot;-all&quot; can be used to disable all features.</dd> 
 
<dd>The default set of features enabled are all WebAssembly proposals that are at phase 4 or after. This means that the default set of features accepted are relatively bleeding edge. Versions of the WebAssembly specification can also be selected. The &quot;wasm1&quot; or &quot;mvp&quot; feature can select the original WebAssembly specification and &quot;wasm2&quot; can be used to select the 2.0 version.</dd> 
 
<dd>Available feature options can be found in the wasmparser crate: &lt;https://github.com/bytecodealliance/wasm-tools/blob/main/crates/wasmparser/src/features.rs&gt;</dd>
</dl>
<p><b>--allow-confusing-unicode</b></p>
<dl> 
 
<dd>Whether or not &quot;confusing unicode characters&quot; are allowed to be present in `*.wast` files.</dd> 
 
<dd>The default for this is `false`.</dd>
</dl>
<p><b>-a</b>, <b>--assert</b> &lt;ASSERT&gt;</p>
<dl> 
 
<dd>Perform extra internal assertions in `wasm-tools` itself over the provided test.</dd> 
 
<dd>This is used within the testing of `wasm-tools` itself to perform more tests by default such as asserting that the text format round-trips where possible. Asserts can be listed here to perform extra checks when validating the `*.wast` input.</dd> 
 
<dd>[possible values: default, pretty-whitespace, snapshot-print, snapshot-json, snapshot-folded, test-folded, no-test-folded, permissive]</dd>
</dl>
<p><b>--snapshot</b> &lt;SNAPSHOT&gt;</p>
<dl> 
 
<dd>Directory to place snapshots in with `--assert snapshot-*` flags</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Print help (see a summary with '-h')</dd>
</dl>
