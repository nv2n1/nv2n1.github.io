---

title: "opt(1)"
name: "opt"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opt/"
description: "opt – LLVM optimizer"
---

<p>opt – LLVM optimizer</p> <h2>SYNOPSIS</h2>
<pre><code>opt [options] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>opt</b> command is the modular LLVM optimizer and analyzer. It takes LLVM source files as input, runs the specified optimizations or analyses on it, and then outputs the optimized file. The optimizations available via <b>opt</b> depend upon what libraries were linked into it as well as any additional libraries that have been loaded with the <b>-load</b> option. Use the <b>-help</b> option to determine what optimizations you can use.</p>
<p>If <b>filename</b> is omitted from the command line or is “<b>-</b>”, <b>opt</b> reads its input from standard input. Inputs can be in either the LLVM assembly language format (<b>.ll</b>) or the LLVM bitcode format (<b>.bc</b>).</p>
<p>If an output filename is not specified with the <b>-o</b> option, <b>opt</b> writes its output to the standard output.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-f</b></dt> 
<dd>Enable binary output on terminals. Normally, <b>opt</b> will refuse to write raw bitcode output if the output stream is a terminal. With this option, <b>opt</b> will write raw bitcode regardless of the output device.</dd>
</dl><dl> 
<dt><b>-help</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><dl> 
<dt><b>-o &lt;filename&gt;</b></dt> 
<dd>Specify the output filename.</dd>
</dl><dl> 
<dt><b>-S</b></dt> 
<dd>Write output in LLVM intermediate language (instead of bitcode).</dd>
</dl><dl> 
<dt><b>-passes=&lt;string&gt;</b></dt> 
<dd>A textual (comma-separated) description of the pass pipeline, e.g., <b>-passes=&quot;sroa,instcombine&quot;</b>. See invoking opt &lt;../NewPassManager.html#invoking-opt&gt; for more details on the pass pipeline syntax.</dd>
</dl><dl> 
<dt><b>-strip-debug</b></dt> 
<dd>This option causes opt to strip debug information from the module before applying other optimizations. It is essentially the same as <i>-strip</i> but it ensures that stripping of debug information is done first.</dd>
</dl><dl> 
<dt><b>-verify-each</b></dt> 
<dd>This option causes opt to add a verify pass after every pass otherwise specified on the command line (including <i>-verify</i>). This is useful for cases where it is suspected that a pass is creating an invalid module but it is not clear which pass is doing it.</dd>
</dl><dl> 
<dt><b>-stats</b></dt> 
<dd>Print statistics.</dd>
</dl><dl> 
<dt><b>--save-stats, --save-stats=cwd, --save-stats=obj</b></dt> 
<dd>Save LLVM statistics to a file in the current directory (<b>--save-stats</b>/”–save-stats=cwd”) or the directory of the output file (”–save-stats=obj”) in JSON format.</dd>
</dl><dl> 
<dt><b>-time-passes</b></dt> 
<dd>Record the amount of time needed for each pass and print it to standard error.</dd>
</dl><dl> 
<dt><b>-debug</b></dt> 
<dd>If this is a debug build, this option will enable debug printouts from passes which use the <b>LLVM_DEBUG()</b> macro. See the LLVM Programmer’s Manual &lt;../ProgrammersManual.html&gt;, section <b>#DEBUG</b> for more information.</dd>
</dl><dl> 
<dt><b>-load=&lt;plugin&gt;</b></dt> 
<dd>Load the dynamic object <b>plugin</b>. This object should register new optimization or analysis passes. Once loaded, the object will add new command line options to enable various optimizations or analyses. To see the new complete list of optimizations, use the <b>-help</b> and <b>-load</b> options together. For example:</dd>
</dl> 
<pre>opt -load=plugin.so -help
</pre>
<dl> 
<dt><b>-print-passes</b></dt> 
<dd>Print all available passes and exit.</dd>
</dl><h2>EXIT STATUS</h2>
<p>If <b>opt</b> succeeds, it will exit with 0. Otherwise, if an error occurs, it will exit with a non-zero value.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
