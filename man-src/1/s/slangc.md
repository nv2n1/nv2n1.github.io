---
title: "slangc(1)"
name: "slangc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slangc/"
description: "slangc – Slang Compiler"
---

<p>slangc – Slang Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>slangc [options...] [--] &lt;input files&gt;</code></pre><h2>DESCRIPTION</h2>
<p>General =======</p>
<p>General options</p>
<p><b>-D</b>&lt;name&gt;[=&lt;value&gt;], <b>-D</b> &lt;name&gt;[=&lt;value&gt;]: Insert a preprocessor macro.</p>
<dl> 
 
<dd>The space between - D and &lt;name&gt; is optional. If no &lt;value&gt; is specified, Slang will define the macro with an empty value.</dd>
</dl>
<p><b>-depfile</b> &lt;path&gt;: Save the source file dependency list in a file.</p>
<p><b>-entry</b> &lt;name&gt;: Specify the name of an entry-point function.</p>
<dl> 
 
<dd>When compiling from a single file, this defaults to main if you specify a stage using <b>-stage</b>. Multiple <b>-entry</b> options may be used in a single invocation. When they do, the file associated with the entry point will be the first one found when searching to the left in the command line. If no <b>-entry</b> options are given, compiler will use [shader(...)] attributes to detect entry points.</dd>
</dl>
<p><b>-specialize</b> &lt;typename&gt;: Specialize the last entrypoint with &lt;typename&gt;.</p>
<p><b>-emit-ir</b>: Emit IR typically as a '.slang-module' when outputting to a container.</p>
<p><b>-h</b> or <b>-h</b> &lt;help-category&gt;: Print this message, or help in specified category.</p>
<dl> 
 
<dd>To get a list of values that can be used for &lt;help-category&gt;, use &quot;slangc <b>-h</b> help-category&quot;</dd>
</dl>
<p><b>-help-style</b> &lt;help-style&gt;: Help formatting style</p>
<dl> 
 
<dd>To get a list of values that can be used for &lt;help-style&gt;, use &quot;slangc <b>-h</b> help-style&quot;</dd>
</dl>
<p><b>-I</b>&lt;path&gt;, <b>-I</b> &lt;path&gt;: Add a path to be used in resolving '#include' and 'import' operations.</p>
<p><b>-lang</b> &lt;language&gt;: Set the language for the following input files.</p>
<dl> 
 
<dd>To get a list of values that can be used for &lt;language&gt;, use &quot;slangc <b>-h</b> language&quot;</dd>
</dl>
<p><b>-matrix-layout-column-major</b>: Set the default matrix layout to column-major.</p>
<p><b>-matrix-layout-row-major</b>: Set the default matrix layout to row-major.</p>
<p><b>-restrictive-capability-check</b>: Many capability warnings will become an error.</p>
<p><b>-ignore-capabilities</b>: Do not warn or error if capabilities are violated</p>
<p><b>-minimum-slang-optimization</b>: Perform minimum code optimization in Slang to favor compilation time.</p>
<p><b>-disable-non-essential-validations</b>: Disable non-essential IR validations such as use of uninitialized variables.</p>
<p><b>-disable-source-map</b>: Disable source mapping in the Obfuscation.</p>
<p><b>-module-name</b> &lt;name&gt;: Set the module name to use when compiling multiple .slang source files into a single module.</p>
<p><b>-o</b> &lt;path&gt;: Specify a path where generated output should be written.</p>
<dl> 
 
<dd>If no <b>-target</b> or <b>-stage</b> is specified, one may be inferred from file extension (see &lt;file-extension&gt;). If multiple <b>-target</b> options and a single <b>-entry</b> are present, each <b>-o</b> associates with the first <b>-target</b> to its left. Otherwise, if multiple <b>-entry</b> options are present, each <b>-o</b> associates with the first <b>-entry</b> to its left, and with the <b>-target</b> that matches the one inferred from &lt;path&gt;.</dd>
</dl>
<p><b>-profile</b> &lt;profile&gt;[+&lt;capability&gt;...]: Specify the shader profile for code generation.</p>
<dl> 
 
<dd>Accepted profiles are: * sm_{4_0,4_1,5_0,5_1,6_0,6_1,6_2,6_3,6_4,6_5,6_6} * glsl_{110,120,130,140,150,330,400,410,420,430,440,450,460} Additional profiles that include <b>-stage</b> information: * {vs,hs,ds,gs,ps}_&lt;version&gt; See <b>-capability</b> for information on &lt;capability&gt; When multiple <b>-target</b> options are present, each <b>-profile</b> associates with the first <b>-target</b> to its left. To get a list of values that can be used for &lt;capability&gt;, use &quot;slangc <b>-h</b> capability&quot;</dd>
</dl>
<p><b>-stage</b> &lt;stage&gt;: Specify the stage of an entry-point function.</p>
<dl> 
 
<dd>When multiple <b>-entry</b> options are present, each <b>-stage</b> associated with the first <b>-entry</b> to its left. May be omitted if entry-point function has a [shader(...)] attribute; otherwise required for each <b>-entry</b> option. To get a list of values that can be used for &lt;stage&gt;, use &quot;slangc <b>-h</b> stage&quot;</dd>
</dl>
<p><b>-target</b> &lt;target&gt;: Specifies the format in which code should be generated.</p>
<dl> 
 
<dd>To get a list of values that can be used for &lt;target&gt;, use &quot;slangc <b>-h</b> target&quot;</dd>
</dl>
<p><b>-v</b>, <b>-version</b>: Display the build version. This is the contents of git describe <b>--tags</b>.</p>
<dl> 
 
<dd>It is typically only set from automated builds(such as distros available on github).A user build will by default be 'unknown'.</dd>
</dl>
<p><b>-std</b> &lt;language-version&gt;: Specifies the language standard that should be used.</p>
<dl> 
 
<dd>To get a list of values that can be used for &lt;language-version&gt;, use &quot;slangc <b>-h</b> language-version&quot;</dd>
</dl>
<p><b>-warnings-as-errors</b> all or <b>-warnings-as-errors</b> &lt;id&gt;[,&lt;id&gt;...]: all - Treat all warnings as errors.</p>
<dl> 
 
<dd>&lt;id&gt;[,&lt;id&gt;...]: Treat specific warning ids as errors.</dd>
</dl>
<p><b>-warnings-disable</b> &lt;id&gt;[,&lt;id&gt;...]: Disable specific warning ids.</p>
<p><b>-W</b>&lt;id&gt;: Enable a warning with the specified id.</p>
<p><b>-Wno-</b>&lt;id&gt;: Disable warning with &lt;id&gt;</p>
<p><b>-dump-warning-diagnostics</b>: Dump to output list of warning diagnostic numeric and name ids.</p>
<p><b>--</b>: Treat the rest of the command line as input files.</p>
<p><b>-report-downstream-time</b>: Reports the time spent in the downstream compiler.</p>
<p><b>-report-perf-benchmark</b>: Reports compiler performance benchmark results.</p>
<p><b>-report-detailed-perf-benchmark</b>: Reports compiler performance benchmark results for each intermediate pass (implies</p>
<p><b>-report-perf-benchmark</b>).</p>
<p><b>-report-checkpoint-intermediates</b>: Reports information about checkpoint contexts used for reverse-mode automatic</p>
<dl> 
 
<dd>differentiation.</dd>
</dl>
<p><b>-report-dynamic-dispatch-sites</b>: Reports information about dynamic dispatch sites for interface calls.</p>
<p><b>-skip-spirv-validation</b>: Skips spirv validation.</p>
<p><b>-source-embed-style</b> &lt;source-embed-style&gt;: If source embedding is enabled, defines the style used. When enabled (with</p>
<dl> 
 
<dd>any style other than `none`), will write compile results into embeddable source for the target language. If no output file is specified, the output is written to stdout. If an output file is specified it is written either to that file directly (if it is appropriate for the target language), or it will be output to the filename with an appropriate extension.</dd> 
 
<dd>Note for C/C++ with u16/u32/u64 types it is necessary to have &quot;#include &lt;stdint.h&gt;&quot; before the generated file. To get a list of values that can be used for &lt;source-embed-style&gt;, use &quot;slangc <b>-h</b> source-embed-style&quot;</dd>
</dl>
<p><b>-source-embed-name</b> &lt;name&gt;: The name used as the basis for variables output for source embedding.</p>
<p><b>-source-embed-language</b> &lt;language&gt;: The language to be used for source embedding. Defaults to C/C++. Currently only</p>
<dl> 
 
<dd>C/C++ are supported To get a list of values that can be used for &lt;language&gt;, use &quot;slangc <b>-h</b> language&quot;</dd>
</dl>
<p><b>-disable-short-circuit</b>: Disable short-circuiting for &quot;&amp;&amp;&quot; and &quot;||&quot; operations</p>
<p><b>-unscoped-enum</b>: Treat enums types as unscoped by default.</p>
<p><b>-preserve-params</b>: Preserve all resource parameters in the output code, even if they are not used by the shader.</p>
<p><b>-conformance</b> &lt;typeName&gt;:&lt;interfaceName&gt;[=&lt;sequentialID&gt;]: Include additional type conformance during linking for</p>
<dl> 
 
<dd>dynamic dispatch.</dd>
</dl>
<p><b>-reflection-json</b> &lt;path&gt;: Emit reflection data in JSON format to a file.</p>
<p><b>-msvc-style-bitfield-packing</b>: Pack bitfields according to MSVC rules (msb first, new field when underlying type size</p>
<dl> 
 
<dd>changes) rather than gcc-style (lsb first)</dd>
</dl>
<p>Target ======</p>
<p>Target code generation options</p>
<p><b>-capability</b> &lt;capability&gt;[+&lt;capability&gt;...]: Add optional capabilities to a code generation target. See Capabilities</p>
<dl> 
 
<dd>below. To get a list of values that can be used for &lt;capability&gt;, use &quot;slangc <b>-h</b> capability&quot;</dd>
</dl>
<p><b>-default-image-format-unknown</b>: Set the format of R/W images with unspecified format to 'unknown'. Otherwise try to</p>
<dl> 
 
<dd>guess the format.</dd>
</dl>
<p><b>-disable-dynamic-dispatch</b>: Disables generating dynamic dispatch code.</p>
<p><b>-disable-specialization</b>: Disables generics and specialization pass.</p>
<p><b>-fp-mode</b> &lt;fp-mode&gt;, <b>-floating-point-mode</b> &lt;fp-mode&gt;: Control floating point optimizations</p>
<dl> 
 
<dd>To get a list of values that can be used for &lt;fp-mode&gt;, use &quot;slangc <b>-h</b> fp-mode&quot;</dd>
</dl>
<p><b>-denorm-mode-fp16</b> &lt;fp-denormal-mode&gt;: Control handling of 16-bit denormal floating point values in SPIR-V (any,</p>
<dl> 
 
<dd>preserve, ftz) To get a list of values that can be used for &lt;fp-denormal-mode&gt;, use &quot;slangc <b>-h</b> fp-denormal-mode&quot;</dd>
</dl>
<p><b>-denorm-mode-fp32</b> &lt;fp-denormal-mode&gt;: Control handling of 32-bit denormal floating point values in SPIR-V and DXIL</p>
<dl> 
 
<dd>(any, preserve, ftz) To get a list of values that can be used for &lt;fp-denormal-mode&gt;, use &quot;slangc <b>-h</b> fp-denormal-mode&quot;</dd>
</dl>
<p><b>-denorm-mode-fp64</b> &lt;fp-denormal-mode&gt;: Control handling of 64-bit denormal floating point values in SPIR-V (any,</p>
<dl> 
 
<dd>preserve, ftz) To get a list of values that can be used for &lt;fp-denormal-mode&gt;, use &quot;slangc <b>-h</b> fp-denormal-mode&quot;</dd>
</dl>
<p><b>-g</b>, <b>-g</b>&lt;debug-info-format&gt;, <b>-g</b>&lt;debug-level&gt;: Include debug information in the generated code, where possible.</p>
<dl> 
 
<dd>&lt;debug-level&gt; is the amount of information, 0..3, unspecified means 2 &lt;debug-info-format&gt; specifies a debugging info format It is valid to have multiple <b>-g</b> options, such as a &lt;debug-level&gt; and a &lt;debug-info-format&gt; To get a list of values that can be used for &lt;debug-info-format&gt;, use &quot;slangc <b>-h</b> debug-info-format&quot; To get a list of values that can be used for &lt;debug-level&gt;, use &quot;slangc <b>-h</b> debug-level&quot;</dd>
</dl>
<p><b>-line-directive-mode</b> &lt;line-directive-mode&gt;: Sets how the `#line` directives should be produced. Available options are:</p>
<dl> 
 
<dd>If not specified, default behavior is to use C-style `#line` directives for HLSL and C/C++ output, and traditional GLSL-style `#line` directives for GLSL output. To get a list of values that can be used for &lt;line-directive-mode&gt;, use &quot;slangc <b>-h</b> line-directive-mode&quot;</dd>
</dl>
<p><b>-O</b>&lt;optimization-level&gt;: Set the optimization level.</p>
<dl> 
 
<dd>To get a list of values that can be used for &lt;optimization-level&gt;, use &quot;slangc <b>-h</b> optimization-level&quot;</dd>
</dl>
<p><b>-obfuscate</b>: Remove all source file information from outputs.</p>
<p><b>-force-glsl-scalar-layout</b>, <b>-fvk-use-scalar-layout</b>: Make data accessed through ConstantBuffer, ParameterBlock,</p>
<dl> 
 
<dd>StructuredBuffer, ByteAddressBuffer and general pointers follow the 'scalar' layout when targeting GLSL or SPIRV.</dd>
</dl>
<p><b>-fvk-use-dx-layout</b>: Pack members using FXCs member packing rules when targeting GLSL or SPIRV.</p>
<p><b>-fvk-use-c-layout</b>: Make data accessed through ConstantBuffer, ParameterBlock, StructuredBuffer, ByteAddressBuffer and</p>
<dl> 
 
<dd>general pointers follow the C/C++ structure layout rules when targeting SPIRV.</dd>
</dl>
<p><b>-fvk-</b>&lt;vulkan-shift&gt;-shift &lt;N&gt; &lt;space&gt;: For example '-fvk-b-shift &lt;N&gt; &lt;space&gt;' shifts by N the inferred binding</p>
<dl> 
 
<dd>numbers for all resources in 'b' registers of space &lt;space&gt;. For a resource attached with :register(bX, &lt;space&gt;) but not [vk::binding(...)], sets its Vulkan descriptor set to &lt;space&gt; and binding number to X + N. If you need to shift the inferred binding numbers for more than one space, provide more than one such option. If more than one such option is provided for the same space, the last one takes effect. If you need to shift the inferred binding numbers for all sets, use 'all' as &lt;space&gt;. * [DXC description](https://github.com/Microsoft/DirectXShaderCompiler/blob/main/docs/SPIR-V.rst#implicit-binding-number-assignment) * [GLSL wiki](https://github.com/KhronosGroup/glslang/wiki/HLSL-FAQ#auto-mapped-binding-numbers) To get a list of values that can be used for &lt;vulkan-shift&gt;, use &quot;slangc <b>-h</b> vulkan-shift&quot;</dd>
</dl>
<p><b>-fvk-bind-globals</b> &lt;N&gt; &lt;descriptor-set&gt;: Places the $Globals cbuffer at descriptor set &lt;descriptor-set&gt; and binding</p>
<dl> 
 
<dd>&lt;N&gt;. It lets you specify the descriptor for the source at a certain register. * [DXC description](https://github.com/Microsoft/DirectXShaderCompiler/blob/main/docs/SPIR-V.rst#implicit-binding-number-assignment)</dd>
</dl>
<p><b>-fvk-invert-y</b>: Negates (additively inverts) SV_Position.y before writing to stage output.</p>
<p><b>-fvk-use-dx-position-w</b>: Reciprocates (multiplicatively inverts) SV_Position.w after reading from stage input. For use</p>
<dl> 
 
<dd>in fragment shaders only.</dd>
</dl>
<p><b>-fvk-use-entrypoint-name</b>: Uses the entrypoint name from the source instead of 'main' in the spirv output.</p>
<p><b>-fvk-use-gl-layout</b>: Use std430 layout instead of D3D buffer layout for raw buffer load/stores.</p>
<p><b>-fspv-reflect</b>: Include reflection decorations in the resulting SPIRV for shader parameters.</p>
<p><b>-enable-effect-annotations</b>: Enables support for legacy effect annotation syntax.</p>
<p><b>-emit-spirv-via-glsl</b>: Generate SPIR-V output by compiling generated GLSL with glslang</p>
<p><b>-emit-spirv-directly</b>: Generate SPIR-V output directly (default)</p>
<p><b>-spirv-core-grammar</b>: A path to a specific spirv.core.grammar.json to use when generating SPIR-V output</p>
<p><b>-incomplete-library</b>: Allow generating code from incomplete libraries with unresolved external functions</p>
<p><b>-bindless-space-index</b> &lt;index&gt;: Specify the space index for the system defined global bindless resource array.</p>
<p><b>-separate-debug-info</b>: Emit debug data to a separate file, and strip it from the main output file.</p>
<p><b>-emit-cpu-via-cpp</b>: Generate CPU targets using C++ (default)</p>
<p><b>-emit-cpu-via-llvm</b>: Generate CPU targets using LLVM</p>
<p><b>-llvm-target-triple</b> &lt;target triple&gt;: Sets the target triple for the LLVM target, enabling cross compilation. The</p>
<dl> 
 
<dd>default value is the host platform.</dd>
</dl>
<p><b>-llvm-cpu</b> &lt;cpu name&gt;: Sets the target CPU for the LLVM target, enabling the extensions and features of that CPU. The</p>
<dl> 
 
<dd>default value is &quot;generic&quot;.</dd>
</dl>
<p><b>-llvm-features</b> &lt;a1,+enable,-disable,...&gt;: Sets a comma-separates list of architecture-specific features for the LLVM</p>
<dl> 
 
<dd>targets.</dd>
</dl>
<p>Downstream ==========</p>
<p>Downstream compiler options</p>
<p>-&lt;compiler&gt;-path &lt;path&gt;: Specify path to a downstream &lt;compiler&gt; executable or library.</p>
<dl> 
 
<dd>To get a list of values that can be used for &lt;compiler&gt;, use &quot;slangc <b>-h</b> compiler&quot;</dd>
</dl>
<p><b>-default-downstream-compiler</b> &lt;language&gt; &lt;compiler&gt;: Set a default compiler for the given language. See <b>-lang</b> for the</p>
<dl> 
 
<dd>list of languages. To get a list of values that can be used for &lt;language&gt;, use &quot;slangc <b>-h</b> language&quot; To get a list of values that can be used for &lt;compiler&gt;, use &quot;slangc <b>-h</b> compiler&quot;</dd>
</dl>
<p><b>-X</b>&lt;compiler&gt; &lt;option&gt; <b>-X</b>&lt;compiler&gt;... &lt;options&gt; <b>-X</b>.: Pass arguments to downstream &lt;compiler&gt;. Just <b>-X</b>&lt;compiler&gt;</p>
<dl> 
 
<dd>passes just the next argument to the downstream compiler. <b>-X</b>&lt;compiler&gt;... options <b>-X</b>. will pass *all* of the options inbetween the opening <b>-X</b> and <b>-X</b>. to the downstream compiler. To get a list of values that can be used for &lt;compiler&gt;, use &quot;slangc <b>-h</b> compiler&quot;</dd>
</dl>
<p><b>-pass-through</b> &lt;compiler&gt;: Pass the input through mostly unmodified to the existing compiler &lt;compiler&gt;.</p>
<dl> 
 
<dd>These are intended for debugging/testing purposes, when you want to be able to see what these existing compilers do with the &quot;same&quot; input and options To get a list of values that can be used for &lt;compiler&gt;, use &quot;slangc <b>-h</b> compiler&quot;</dd>
</dl>
<p>Debugging =========</p>
<p>Compiler debugging/instrumentation options</p>
<p><b>-dump-ast</b>: Dump the AST to a .slang-ast file next to the input.</p>
<p><b>-dump-intermediate-prefix</b> &lt;prefix&gt;: File name prefix for <b>-dump-intermediates</b> outputs, default is no prefix</p>
<p><b>-dump-intermediates</b>: Dump intermediate outputs for debugging.</p>
<p><b>-dump-ir</b>: Dump the IR after every pass for debugging.</p>
<p><b>-dump-ir-ids</b>: Dump the IDs with <b>-dump-ir</b> (debug builds only)</p>
<p><b>-E</b>, <b>-output-preprocessor</b>: Output the preprocessing result and exit.</p>
<p><b>-no-codegen</b>: Skip the code generation step, just check the code and generate layout.</p>
<p><b>-output-includes</b>: Print the hierarchy of the processed source files.</p>
<p><b>-serial-ir</b>: [REMOVED] Serialize the IR between front-end and back-end.</p>
<p><b>-skip-codegen</b>: Skip the code generation phase.</p>
<p><b>-validate-ir</b>: Validate the IR after select intermediate passes.</p>
<p><b>-validate-ir-detailed</b>: Perform debug validation on IR after each intermediate pass.</p>
<p><b>-dump-ir-before</b> &lt;pass-names&gt;: Dump IR before specified pass, may be specified more than once</p>
<p><b>-dump-ir-after</b> &lt;pass-names&gt;: Dump IR after specified pass, may be specified more than once</p>
<p><b>-verbose-paths</b>: When displaying diagnostic output aim to display more detailed path information. In practice this is</p>
<dl> 
 
<dd>typically the complete 'canonical' path to the source file used.</dd>
</dl>
<p><b>-verify-debug-serial-ir</b>: Verify IR in the front-end.</p>
<p><b>-dump-module</b>: Disassemble and print the module IR.</p>
<p><b>-get-module-info</b>: Print the name and version of a serialized IR Module</p>
<p><b>-get-supported-module-versions</b>: Print the minimum and maximum module versions this compiler supports</p>
<p>Experimental ============</p>
<p>Experimental options (use at your own risk)</p>
<p><b>-file-system</b> &lt;file-system-type&gt;: Set the filesystem hook to use for a compile request.</p>
<dl> 
 
<dd>To get a list of values that can be used for &lt;file-system-type&gt;, use &quot;slangc <b>-h</b> file-system-type&quot;</dd>
</dl>
<p><b>-heterogeneous</b>: Output heterogeneity-related code.</p>
<p><b>-no-mangle</b>: Do as little mangling of names as possible.</p>
<p><b>-no-hlsl-binding</b>: Do not include explicit parameter binding semantics in the output HLSL code,except for parameters</p>
<dl> 
 
<dd>that has explicit bindings in the input source.</dd>
</dl>
<p><b>-no-hlsl-pack-constant-buffer-elements</b>: Do not pack elements of constant buffers into structs in the output HLSL code.</p>
<p><b>-validate-uniformity</b>: Perform uniformity validation analysis.</p>
<p><b>-allow-glsl</b>: Enable GLSL as an input language.</p>
<p><b>-enable-experimental-passes</b>: Enable experimental compiler passes</p>
<p><b>-enable-experimental-dynamic-dispatch</b>: Enable experimental dynamic dispatch features</p>
<p><b>-embed-downstream-ir</b>: Embed downstream IR into emitted slang IR</p>
<p><b>-experimental-feature</b>: Enable experimental features (loading builtin neural module)</p>
<p><b>-enable-experimental-rich-diagnostics</b>: Enable experimental rich diagnostics with enhanced formatting and details</p>
<p>Deprecated ==========</p>
<p>Deprecated options (allowed but ignored; may be removed in future)</p>
<p><b>-parameter-blocks-use-register-spaces</b>: Parameter blocks will use register spaces</p>
<p><b>-zero-initialize</b>: Initialize all variables to zero.Structs will set all struct-fields without an init expression to</p>
<dl> 
 
<dd>0.All variables will call their default constructor if not explicitly initialized as usual.</dd>
</dl>
<p>Getting Help for Specific Categories =====================================</p>
<p>To get help for a specific category of options or values, use: slangc <b>-h</b> &lt;help-category&gt;</p>
<dl> 
 
<dd>&lt;help-category&gt; can be: General, Target, Downstream, Debugging, Repro, Experimental, Internal, Deprecated, compiler, language, language-version, archive-type, line-directive-mode, debug-info-format, fp-mode, fp-denormal-mode, help-style, optimization-level, debug-level, file-system-type, source-embed-style, target, stage, vulkan-shift, capability, file-extension, help-category</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>slangc</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>slangc</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info slangc</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
