---

title: "llc(1)"
name: "llc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llc/"
description: "llc – LLVM static compiler"
---

<p>llc – LLVM static compiler</p> <h2>SYNOPSIS</h2>
<pre><code>llc [options] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llc</b> command compiles LLVM source inputs into assembly language for a specified architecture. The assembly language output can then be passed through a native assembler and linker to generate a native executable.</p>
<p>The choice of architecture for the output assembly code is automatically determined from the input file, unless the <b>-march</b> option is used to override the default.</p> <h2>OPTIONS</h2>
<p>If <b>filename</b> is “<b>-</b>” or omitted, <b>llc</b> reads from standard input. Otherwise, it will read from <b>filename</b>. Inputs can be in either the LLVM assembly language format (<b>.ll</b>) or the LLVM bitcode format (<b>.bc</b>).</p>
<p>If the <b>-o</b> option is omitted, then <b>llc</b> will send its output to standard output if the input is from standard input. If the <b>-o</b> option specifies “<b>-</b>”, then the output will also be sent to standard output.</p>
<p>If no <b>-o</b> option is specified and an input file other than “<b>-</b>” is specified, then <b>llc</b> creates the output filename by taking the input filename, removing any existing <b>.bc</b> extension, and adding a <b>.s</b> suffix.</p>
<p>Other <b>llc</b> options are described below.</p> <h3>End-user Options</h3> <dl> 
<dt><b>-help</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><dl> 
<dt><b>-M</b></dt> 
<dd>Pass target-specific InstPrinter options. Refer to the <b>-M</b> option of <b>llvm-objdump(1) &lt;llvm-objdump.html&gt;</b>.</dd>
</dl><dl> 
<dt><b>-o &lt;filename&gt;</b></dt> 
<dd>Use <b>&lt;filename&gt;</b> as the output filename. See the summary above for more details.</dd>
</dl><dl> 
<dt><b>-O=uint</b></dt> 
<dd>Generate code at different optimization levels. These correspond to the <b>-O0</b>, <b>-O1</b>, <b>-O2</b>, and <b>-O3</b> optimization levels used by <b>clang</b>.</dd>
</dl><dl> 
<dt><b>-mtriple=&lt;target triple&gt;</b></dt> 
<dd>Override the target triple specified in the input file with the specified string.</dd>
</dl><dl> 
<dt><b>-march=&lt;arch&gt;</b></dt> 
<dd>Specify the architecture for which to generate assembly, overriding the target encoded in the input file. See the output of <b>llc -help</b> for a list of valid architectures. By default this is inferred from the target triple or autodetected to the current architecture.</dd>
</dl><dl> 
<dt><b>-mcpu=&lt;cpuname&gt;</b></dt> 
<dd>Specify a specific chip in the current architecture to generate code for. By default this is inferred from the target triple and autodetected to the current architecture. For a list of available CPUs, use:</dd>
</dl> 
<pre>llvm-as &lt; /dev/null | llc -march=xyz -mcpu=help
</pre>
<dl> 
<dt><b>-filetype=&lt;output file type&gt;</b></dt> 
<dd>Specify what kind of output <b>llc</b> should generated. Options are: <b>asm</b> for textual assembly ( <b>'.s'</b>), <b>obj</b> for native object files (<b>'.o'</b>) and <b>null</b> for not emitting anything (for performance testing). <p>Note that not all targets support all options.</p> </dd>
</dl><dl> 
<dt><b>-mattr=a1,+a2,-a3,...</b></dt> 
<dd>Override or control specific attributes of the target, such as whether SIMD operations are enabled or not. The default set of attributes is set by the current CPU. For a list of available attributes, use:</dd>
</dl> 
<pre>llvm-as &lt; /dev/null | llc -march=xyz -mattr=help
</pre>
<dl> 
<dt><b>--frame-pointer</b></dt> 
<dd>Specify effect of frame pointer elimination optimization (all,non-leaf,none).</dd>
</dl><dl> 
<dt><b>--disable-excess-fp-precision</b></dt> 
<dd>Disable optimizations that may produce excess precision for floating point. Note that this option can dramatically slow down code on some systems (e.g. X86).</dd>
</dl><dl> 
<dt><b>--enable-no-infs-fp-math</b></dt> 
<dd>Enable optimizations that assume no Inf values.</dd>
</dl><dl> 
<dt><b>--enable-no-nans-fp-math</b></dt> 
<dd>Enable optimizations that assume no NAN values.</dd>
</dl><dl> 
<dt><b>--enable-no-signed-zeros-fp-math</b></dt> 
<dd>Enable FP math optimizations that assume the sign of 0 is insignificant.</dd>
</dl><dl> 
<dt><b>--enable-no-trapping-fp-math</b></dt> 
<dd>Enable setting the FP exceptions build attribute not to use exceptions.</dd>
</dl><dl> 
<dt><b>--stats</b></dt> 
<dd>Print statistics recorded by code-generation passes.</dd>
</dl><dl> 
<dt><b>--save-stats, --save-stats=cwd, --save-stats=obj</b></dt> 
<dd>Save LLVM statistics to a file in the current directory (<b>--save-stats</b>/”–save-stats=cwd”) or the directory of the output file (”–save-stats=obj”) in JSON format.</dd>
</dl><dl> 
<dt><b>--time-passes</b></dt> 
<dd>Record the amount of time needed for each pass and print a report to standard error.</dd>
</dl><dl> 
<dt><b>--load=&lt;dso_path&gt;</b></dt> 
<dd>Dynamically load <b>dso_path</b> (a path to a dynamically shared object) that implements an LLVM target. This will permit the target name to be used with the <b>-march</b> option so that code can be generated for that target.</dd>
</dl><dl> 
<dt><b>-meabi=[default|gnu|4|5]</b></dt> 
<dd>Specify which EABI version should conform to. Valid EABI versions are <i>gnu</i>, <i>4</i> and <i>5</i>. Default value (<i>default</i>) depends on the triple.</dd>
</dl><dl> 
<dt><b>-stack-size-section</b></dt> 
<dd>Emit the .stack_sizes section which contains stack size metadata. The section contains an array of pairs of function symbol values (pointer size) and stack sizes (unsigned LEB128). The stack size values only include the space allocated in the function prologue. Functions with dynamic stack allocations are not included.</dd>
</dl><dl> 
<dt><b>-remarks-section</b></dt> 
<dd>Emit the __remarks (MachO) section which contains metadata about remark diagnostics.</dd>
</dl><h3>Tuning/Configuration Options</h3> <dl> 
<dt><b>--print-after-isel</b></dt> 
<dd>Print generated machine code after instruction selection (useful for debugging).</dd>
</dl><dl> 
<dt><b>--regalloc=&lt;allocator&gt;</b></dt> 
<dd>Specify the register allocator to use. Valid register allocators are: <p><i>basic</i></p> </dd>
</dl> <p>Basic register allocator.</p><p><i>fast</i></p> <p>Fast register allocator. It is the default for unoptimized code.</p><p><i>greedy</i></p> <p>Greedy register allocator. It is the default for optimized code.</p><p><i>pbqp</i></p> <p>Register allocator based on ‘Partitioned Boolean Quadratic Programming’.</p><dl> 
<dt><b>--spiller=&lt;spiller&gt;</b></dt> 
<dd>Specify the spiller to use for register allocators that support it. Currently this option is used only by the linear scan register allocator. The default <b>spiller</b> is <i>local</i>. Valid spillers are: <p><i>simple</i></p> </dd>
</dl> <p>Simple spiller</p><p><i>local</i></p> <p>Local spiller</p><h3>Intel IA-32-specific Options</h3> <dl> 
<dt><b>--x86-asm-syntax=[att|intel]</b></dt> 
<dd>Specify whether to emit assembly code in AT&amp;T syntax (the default) or Intel syntax.</dd>
</dl><h2>EXIT STATUS</h2>
<p>If <b>llc</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lli/">lli</a>(1) &lt;lli.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
