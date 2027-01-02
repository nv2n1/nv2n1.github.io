---
title: "wasm-tools-smith(1)"
name: "wasm-tools-smith"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wasm-tools-smith/"
description: "wasm-tools smith – A WebAssembly test case generator."
---

<p>wasm-tools smith – A WebAssembly test case generator.</p> <h2>SYNOPSIS</h2>
<pre><code>wasm-tools smith [OPTIONS] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p>A WebAssembly test case generator.</p>
<p>Given an arbitrary input seed, `wasm-smith` generates a valid WebAssembly module. The input seed is interpreted as a series of predetermined choices through a decision tree. Given the same input seed, `wasm-smith` will always generate the same output WebAssembly module; it is deterministic. Larger input seeds tend to generate larger WebAssembly modules. Small changes to the input seed tends to produce a small change to the output WebAssembly module. These properties, taken together, make `wasm-smith` suitable for use not just with purely random input seeds, but also with coverage-guided, mutation-based fuzzing engines like libFuzzer and AFL.</p>
<p>## Example</p>
<p>Generate a WebAssembly module from 100 bytes of random data:</p>
<p>$ head <b>-c</b> 100 <i>/dev/urandom</i> | wasm-smith <b>-o</b> test.wasm</p>
<p>## Exit Codes</p>
<p>* 0: Success.</p>
<p>* 1: An unexpected failure occurred.</p>
<p>* 2: Failed to generate a Webassembly module from the input seed. (Happens rarely; try again with a new input.)</p> <h3>Arguments:</h3>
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
<p><b>--ensure-termination</b></p>
<dl> 
 
<dd>Ensure that execution of generated Wasm modules will always terminate.</dd> 
 
<dd>This inserts a global &quot;fuel&quot; counter that is decremented at loop headers and in function prologues. When the fuel reaches 0, a trap is raised to terminate execution. Control the default amount of fuel with the `--fuel` flag.</dd> 
 
<dd>Note that when combined with `--allow-invalid-funcs` this subcommand may return an error because arbitrary function bodies taken from input bytes cannot be validated to ensure they always terminate.</dd>
</dl>
<p><b>-f</b>, <b>--fuel</b> &lt;FUEL&gt;</p>
<dl> 
 
<dd>The default amount of fuel used with `--ensure-termination`.</dd> 
 
<dd>This is roughly the number of loop iterations and function calls that will be executed before a trap is raised to prevent infinite loops.</dd>
</dl>
<p><b>-c</b>, <b>--config</b> &lt;CONFIG&gt;</p>
<dl> 
 
<dd>JSON configuration file with settings to control the wasm output</dd>
</dl>
<p><b>--available-imports</b> &lt;AVAILABLE_IMPORTS&gt;</p>
<dl> 
 
<dd>The imports that may be used when generating the module.</dd> 
 
<dd>When unspecified, any arbitrary import can be generated.</dd> 
 
<dd>To only allow specific imports, provide a file path of a WebAssembly module which describes the imports allowed.</dd> 
 
<dd>Note that [`Self::min_imports`] is ignored when `available_imports` are enabled.</dd> 
 
<dd>The provided value must be a valid binary encoding of a WebAssembly module. `wasm-smith` will panic if the module cannot be parsed.</dd>
</dl>
<p><b>--exports</b> &lt;EXPORTS&gt;</p>
<dl> 
 
<dd>If provided, the generated module will have exports with exactly the same names and types as those in the provided WebAssembly module. The implementation (e.g. function bodies, global initializers) of each export in the generated module will be random and unrelated to the implementation in the provided module.</dd> 
 
<dd>Defaults to `None` which means arbitrary exports will be generated.</dd> 
 
<dd>To specify which exports the generated modules should have, set this field to a WebAssembly module which describes the desired exports. To generate modules with varying exports that meet some constraints, consider randomly generating the value for this field.</dd> 
 
<dd>The provided value must be a valid binary encoding of a WebAssembly module. `wasm-smith` will panic if the module cannot be parsed.</dd> 
 
<dd># Module Limits</dd> 
 
<dd>All types, functions, globals, memories, tables, tags, and exports that are needed to provide the required exports will be generated, even if it causes the resulting module to exceed the limits defined in [`Self::max_type_size`], [`Self::max_types`], [`Self::max_funcs`], [`Self::max_globals`], [`Self::max_memories`], [`Self::max_tables`], [`Self::max_tags`], or [`Self::max_exports`].</dd>
</dl>
<p><b>--module-shape</b> &lt;MODULE_SHAPE&gt;</p>
<dl> 
 
<dd>If provided, the generated module will have imports and exports with exactly the same names and types as those in the provided WebAssembly module.</dd> 
 
<dd>Defaults to `None` which means arbitrary imports and exports will be generated.</dd> 
 
<dd>Note that [`Self::available_imports`] and [`Self::exports`] are ignored when `module_shape` is enabled.</dd> 
 
<dd>The provided value must be a valid binary encoding of a WebAssembly module. `wasm-smith` will panic if the module cannot be parsed.</dd> 
 
<dd># Module Limits</dd> 
 
<dd>All types, functions, globals, memories, tables, tags, imports, and exports that are needed to provide the required imports and exports will be generated, even if it causes the resulting module to exceed the limits defined in [`Self::max_type_size`], [`Self::max_types`], [`Self::max_funcs`], [`Self::max_globals`], [`Self::max_memories`], [`Self::max_tables`], [`Self::max_tags`], [`Self::max_imports`], or [`Self::max_exports`].</dd>
</dl>
<p><b>--allow-start-export</b> &lt;ALLOW_START_EXPORT&gt;</p>
<dl> 
 
<dd>Determines whether a `start` export may be included. Defaults to `true`</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--allowed-instructions</b> &lt;ALLOWED_INSTRUCTIONS&gt;</p>
<dl> 
 
<dd>The kinds of instructions allowed in the generated wasm programs. Defaults to all.</dd> 
 
<dd>The categories of instructions match the categories used by the [WebAssembly specification](https://webassembly.github.io/spec/core/syntax/instructions.html); e.g., numeric, vector, control, memory, etc.</dd> 
 
<dd>Additionally, we include finer-grained categories which exclude floating point instructions, e.g. [`InstructionKind::NumericInt`] is a subset of [`InstructionKind::Numeric`] consisting of all numeric instructions which don't involve floats.</dd> 
 
<dd>Note that modifying this setting is separate from the proposal flags; that is, if `simd_enabled() == true` but `allowed_instruction()` does not include vector instructions, the generated programs will not include these instructions but could contain vector types.</dd> 
 
<dd>[`InstructionKind::Numeric`]: crate::InstructionKind::Numeric [`InstructionKind::NumericInt`]: crate::InstructionKind::NumericInt</dd>
</dl>
<p><b>--allow-floats</b> &lt;ALLOW_FLOATS&gt;</p>
<dl> 
 
<dd>Determines whether we generate floating point instructions and types.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--bulk-memory-enabled</b> &lt;BULK_MEMORY_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the bulk memory proposal is enabled for generating instructions.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--canonicalize-nans</b> &lt;CANONICALIZE_NANS&gt;</p>
<dl> 
 
<dd>Returns whether NaN values are canonicalized after all f32/f64 operation. Defaults to false.</dd> 
 
<dd>This can be useful when a generated wasm module is executed in multiple runtimes which may produce different NaN values. This ensures that the generated module will always use the same NaN representation for all instructions which have visible side effects, for example writing floats to memory or float-to-int bitcast instructions.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--disallow-traps</b> &lt;DISALLOW_TRAPS&gt;</p>
<dl> 
 
<dd>Returns whether we should avoid generating code that will possibly trap.</dd> 
 
<dd>For some trapping instructions, this will emit extra instructions to ensure they don't trap, while some instructions will simply be excluded. In cases where we would run into a trap, we instead choose some arbitrary non-trapping behavior. For example, if we detect that a Load instruction would attempt to access out-of-bounds memory, we instead pretend the load succeeded and push 0 onto the stack.</dd> 
 
<dd>One type of trap that we can't currently avoid is StackOverflow. Even when `disallow_traps` is set to true, wasm-smith will eventually generate a program that infinitely recurses, causing the call stack to be exhausted.</dd> 
 
<dd>Defaults to `false`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--exceptions-enabled</b> &lt;EXCEPTIONS_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the exception-handling proposal is enabled for generating instructions.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--export-everything</b> &lt;EXPORT_EVERYTHING&gt;</p>
<dl> 
 
<dd>Export all WebAssembly objects in the module. Defaults to false.</dd> 
 
<dd>This overrides [`Config::min_exports`] and [`Config::max_exports`].</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--gc-enabled</b> &lt;GC_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the GC proposal is enabled when generating a Wasm module.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--custom-page-sizes-enabled</b> &lt;CUSTOM_PAGE_SIZES_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the custom-page-sizes proposal is enabled when generating a Wasm module.</dd> 
 
<dd>Defaults to `false`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--generate-custom-sections</b> &lt;GENERATE_CUSTOM_SECTIONS&gt;</p>
<dl> 
 
<dd>Returns whether we should generate custom sections or not. Defaults to false</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--max-aliases</b> &lt;MAX_ALIASES&gt;</p>
<dl> 
 
<dd>Returns the maximal size of the `alias` section. Defaults to 1000</dd>
</dl>
<p><b>--max-components</b> &lt;MAX_COMPONENTS&gt;</p>
<dl> 
 
<dd>The maximum number of components to use. Defaults to 10.</dd> 
 
<dd>This includes imported components.</dd> 
 
<dd>Note that this is only relevant for components.</dd>
</dl>
<p><b>--max-data-segments</b> &lt;MAX_DATA_SEGMENTS&gt;</p>
<dl> 
 
<dd>The maximum number of data segments to generate. Defaults to 100</dd>
</dl>
<p><b>--max-element-segments</b> &lt;MAX_ELEMENT_SEGMENTS&gt;</p>
<dl> 
 
<dd>The maximum number of element segments to generate. Defaults to 100</dd>
</dl>
<p><b>--max-elements</b> &lt;MAX_ELEMENTS&gt;</p>
<dl> 
 
<dd>The maximum number of elements within a segment to generate. Defaults to 100</dd>
</dl>
<p><b>--max-exports</b> &lt;MAX_EXPORTS&gt;</p>
<dl> 
 
<dd>The maximum number of exports to generate. Defaults to 100</dd>
</dl>
<p><b>--max-funcs</b> &lt;MAX_FUNCS&gt;</p>
<dl> 
<dt>The maximum number of functions to generate. Defaults to 100.</dt> 
<dd>This includes imported</dd>
<dd>functions</dd></dl>
<p><b>--max-globals</b> &lt;MAX_GLOBALS&gt;</p>
<dl> 
<dt>The maximum number of globals to generate. Defaults to 100.</dt> 
<dd>This includes imported</dd>
<dd>globals</dd></dl>
<p><b>--max-imports</b> &lt;MAX_IMPORTS&gt;</p>
<dl> 
 
<dd>The maximum number of imports to generate. Defaults to 100</dd>
</dl>
<p><b>--max-instances</b> &lt;MAX_INSTANCES&gt;</p>
<dl> 
 
<dd>The maximum number of instances to use. Defaults to 10.</dd> 
 
<dd>This includes imported instances.</dd> 
 
<dd>Note that this is only relevant for components.</dd>
</dl>
<p><b>--max-instructions</b> &lt;MAX_INSTRUCTIONS&gt;</p>
<dl> 
 
<dd>The maximum number of instructions to generate in a function body. Defaults to 100.</dd> 
 
<dd>Note that some additional `end`s, `else`s, and `unreachable`s may be appended to the function body to finish block scopes.</dd>
</dl>
<p><b>--max-memories</b> &lt;MAX_MEMORIES&gt;</p>
<dl> 
 
<dd>The maximum number of memories to use. Defaults to 1.</dd> 
 
<dd>This includes imported memories.</dd> 
 
<dd>Note that more than one memory is in the realm of the multi-memory wasm proposal.</dd>
</dl>
<p><b>--max-memory32-bytes</b> &lt;MAX_MEMORY32_BYTES&gt;</p>
<dl> 
 
<dd>The maximum, in bytes, of any 32-bit memory's initial or maximum size.</dd> 
 
<dd>May not be larger than `2**32`.</dd> 
 
<dd>Defaults to `2**32`.</dd>
</dl>
<p><b>--max-memory64-bytes</b> &lt;MAX_MEMORY64_BYTES&gt;</p>
<dl> 
 
<dd>The maximum, in bytes, of any 64-bit memory's initial or maximum size.</dd> 
 
<dd>May not be larger than `2**64`.</dd> 
 
<dd>Defaults to `2**64`.</dd>
</dl>
<p><b>--max-modules</b> &lt;MAX_MODULES&gt;</p>
<dl> 
 
<dd>The maximum number of modules to use. Defaults to 10.</dd> 
 
<dd>This includes imported modules.</dd> 
 
<dd>Note that this is only relevant for components.</dd>
</dl>
<p><b>--max-nesting-depth</b> &lt;MAX_NESTING_DEPTH&gt;</p>
<dl> 
 
<dd>Returns the maximal nesting depth of modules with the component model proposal. Defaults to 10</dd>
</dl>
<p><b>--max-table-elements</b> &lt;MAX_TABLE_ELEMENTS&gt;</p>
<dl> 
 
<dd>The maximum, elements, of any table's initial or maximum size. Defaults to 1 million</dd>
</dl>
<p><b>--max-tables</b> &lt;MAX_TABLES&gt;</p>
<dl> 
 
<dd>The maximum number of tables to use. Defaults to 1.</dd> 
 
<dd>This includes imported tables.</dd> 
 
<dd>Note that more than one table is in the realm of the reference types proposal.</dd>
</dl>
<p><b>--max-tags</b> &lt;MAX_TAGS&gt;</p>
<dl> 
 
<dd>The maximum number of tags to generate. Defaults to 100</dd>
</dl>
<p><b>--max-type-size</b> &lt;MAX_TYPE_SIZE&gt;</p>
<dl> 
 
<dd>Returns the maximal effective size of any type generated by wasm-smith.</dd> 
 
<dd>Note that this number is roughly in units of &quot;how many types would be needed to represent the recursive type&quot;. A function with 8 parameters and 2 results would take 11 types (one for the type, 10 for params/results). A module type with 2 imports and 3 exports would take 6 (module + imports + exports) plus the size of each import/export type. This is a somewhat rough measurement that is not intended to be very precise.</dd> 
 
<dd>Defaults to 1000.</dd>
</dl>
<p><b>--max-types</b> &lt;MAX_TYPES&gt;</p>
<dl> 
 
<dd>The maximum number of types to generate. Defaults to 100</dd>
</dl>
<p><b>--max-values</b> &lt;MAX_VALUES&gt;</p>
<dl> 
 
<dd>The maximum number of values to use. Defaults to 10.</dd> 
 
<dd>This includes imported values.</dd> 
 
<dd>Note that this is irrelevant unless value model support is enabled.</dd>
</dl>
<p><b>--memory64-enabled</b> &lt;MEMORY64_ENABLED&gt;</p>
<dl> 
 
<dd>Returns whether 64-bit memories are allowed. Defaults to true.</dd> 
 
<dd>Note that this is the gate for the memory64 proposal to WebAssembly.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--memory-max-size-required</b> &lt;MEMORY_MAX_SIZE_REQUIRED&gt;</p>
<dl> 
 
<dd>Whether every Wasm memory must have a maximum size specified. Defaults to `false`</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--memory-offset-choices</b> &lt;MEMORY_OFFSET_CHOICES&gt;</p>
<dl> 
 
<dd>Control the probability of generating memory offsets that are in bounds vs. potentially out of bounds.</dd> 
 
<dd>See the `MemoryOffsetChoices` struct for details.</dd>
</dl>
<p><b>--min-data-segments</b> &lt;MIN_DATA_SEGMENTS&gt;</p>
<dl> 
 
<dd>The minimum number of data segments to generate. Defaults to 0</dd>
</dl>
<p><b>--min-element-segments</b> &lt;MIN_ELEMENT_SEGMENTS&gt;</p>
<dl> 
 
<dd>The minimum number of element segments to generate. Defaults to 0</dd>
</dl>
<p><b>--min-elements</b> &lt;MIN_ELEMENTS&gt;</p>
<dl> 
 
<dd>The minimum number of elements within a segment to generate. Defaults to 0</dd>
</dl>
<p><b>--min-exports</b> &lt;MIN_EXPORTS&gt;</p>
<dl> 
 
<dd>The minimum number of exports to generate. Defaults to 0</dd>
</dl>
<p><b>--min-funcs</b> &lt;MIN_FUNCS&gt;</p>
<dl> 
 
<dd>The minimum number of functions to generate. Defaults to 0.</dd> 
 
<dd>This includes imported functions.</dd>
</dl>
<p><b>--min-globals</b> &lt;MIN_GLOBALS&gt;</p>
<dl> 
 
<dd>The minimum number of globals to generate. Defaults to 0.</dd> 
 
<dd>This includes imported globals.</dd>
</dl>
<p><b>--min-imports</b> &lt;MIN_IMPORTS&gt;</p>
<dl> 
 
<dd>The minimum number of imports to generate. Defaults to 0.</dd> 
 
<dd>Note that if the sum of the maximum function[^1], table, global and memory counts is less than the minimum number of imports, then it will not be possible to satisfy all constraints (because imports count against the limits for those element kinds). In that case, we strictly follow the max-constraints, and can fail to satisfy this minimum number.</dd> 
 
<dd>[^1]: the maximum number of functions is also limited by the number of function types arbitrarily chosen; strictly speaking, then, the maximum number of imports that can be created due to max-constraints is `sum(min(num_func_types, max_funcs), max_tables, max_globals, max_memories)`.</dd>
</dl>
<p><b>--min-memories</b> &lt;MIN_MEMORIES&gt;</p>
<dl> 
 
<dd>The minimum number of memories to use. Defaults to 0.</dd> 
 
<dd>This includes imported memories.</dd>
</dl>
<p><b>--min-tables</b> &lt;MIN_TABLES&gt;</p>
<dl> 
 
<dd>The minimum number of tables to use. Defaults to 0.</dd> 
 
<dd>This includes imported tables.</dd>
</dl>
<p><b>--min-tags</b> &lt;MIN_TAGS&gt;</p>
<dl> 
 
<dd>The minimum number of tags to generate. Defaults to 0</dd>
</dl>
<p><b>--min-types</b> &lt;MIN_TYPES&gt;</p>
<dl> 
 
<dd>The minimum number of types to generate. Defaults to 0</dd>
</dl>
<p><b>--min-uleb-size</b> &lt;MIN_ULEB_SIZE&gt;</p>
<dl> 
 
<dd>The minimum size, in bytes, of all leb-encoded integers. Defaults to 1.</dd> 
 
<dd>This is useful for ensuring that all leb-encoded integers are decoded as such rather than as simply one byte. This will forcibly extend leb integers with an over-long encoding in some locations if the size would otherwise be smaller than number returned here.</dd>
</dl>
<p><b>--multi-value-enabled</b> &lt;MULTI_VALUE_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the multi-value results are enabled.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--reference-types-enabled</b> &lt;REFERENCE_TYPES_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the reference types proposal is enabled for generating instructions.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--relaxed-simd-enabled</b> &lt;RELAXED_SIMD_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the Relaxed SIMD proposal is enabled for generating instructions.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--saturating-float-to-int-enabled</b> &lt;SATURATING_FLOAT_TO_INT_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the non-trapping float-to-int conversions proposal is enabled.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--sign-extension-ops-enabled</b> &lt;SIGN_EXTENSION_OPS_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the sign-extension-ops proposal is enabled.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--shared-everything-threads-enabled</b> &lt;SHARED_EVERYTHING_THREADS_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the shared-everything-threads proposal is enabled.</dd> 
 
<dd>The [shared-everything-threads] proposal, among other things, extends `shared` attributes to all WebAssembly objects; it builds on the [threads] proposal.</dd> 
 
<dd>[shared-everything-threads]: https://github.com/WebAssembly/shared-everything-threads [threads]: https://github.com/WebAssembly/threads</dd> 
 
<dd>Defaults to `false`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--simd-enabled</b> &lt;SIMD_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the SIMD proposal is enabled for generating instructions.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--tail-call-enabled</b> &lt;TAIL_CALL_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the tail calls proposal is enabled for generating instructions.</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--table-max-size-required</b> &lt;TABLE_MAX_SIZE_REQUIRED&gt;</p>
<dl> 
 
<dd>Whether every Wasm table must have a maximum size specified. Defaults to `false`</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--threads-enabled</b> &lt;THREADS_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the threads proposal is enabled.</dd> 
 
<dd>The [threads proposal] involves shared linear memory, new atomic instructions, and new `wait` and `notify` instructions.</dd> 
 
<dd>[threads proposal]: https://github.com/WebAssembly/threads/blob/master/proposals/threads/Overview.md</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--allow-invalid-funcs</b> &lt;ALLOW_INVALID_FUNCS&gt;</p>
<dl> 
 
<dd>Indicates whether wasm-smith is allowed to generate invalid function bodies.</dd> 
 
<dd>When enabled this option will enable taking raw bytes from the input byte stream and using them as a wasm function body. This means that the output module is not guaranteed to be valid but can help tickle various parts of validation/compilation in some circumstances as well.</dd> 
 
<dd>Defaults to `false`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--wide-arithmetic-enabled</b> &lt;WIDE_ARITHMETIC_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the [wide-arithmetic proposal] is enabled.</dd> 
 
<dd>[wide-arithmetic proposal]: https://github.com/WebAssembly/wide-arithmetic</dd> 
 
<dd>Defaults to `false`.</dd> 
 
<dd>[possible values: true, false]</dd>
</dl>
<p><b>--extended-const-enabled</b> &lt;EXTENDED_CONST_ENABLED&gt;</p>
<dl> 
 
<dd>Determines whether the [extended-const proposal] is enabled.</dd> 
 
<dd>[extended-const proposal]: https://github.com/WebAssembly/extended-const</dd> 
 
<dd>Defaults to `true`.</dd> 
 
<dd>[possible values: true, false]</dd>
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
