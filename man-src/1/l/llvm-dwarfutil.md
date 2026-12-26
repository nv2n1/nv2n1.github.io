---
title: "llvm-dwarfutil(1)"
name: "llvm-dwarfutil"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-dwarfutil/"
description: "llvm-dwarfutil – A tool to copy and manipulate debug info"
---

<p>llvm-dwarfutil – A tool to copy and manipulate debug info</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-dwarfutil [options] input
  output</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-dwarfutil</b> is a tool to copy and manipulate debug info.</p>
<p>In basic usage, it makes a semantic copy of the input to the output. If any options are specified, the output may be modified along the way, e.g. by removing unused debug info.</p>
<p>If “-” is specified for the input file, the input is read from the program’s standard input stream. If “-” is specified for the output file, the output is written to the standard output stream of the program.</p>
<p>The tool is still in active development.</p> <h2>COMMAND-LINE OPTIONS</h2> <dl> 
<dt><b>--garbage-collection</b></dt> 
<dd>Removes pieces of debug information related to discarded sections. When the linker does section garbage collection the abandoned debug info is left behind. Such abandoned debug info references address ranges using tombstone values. Thus, when this option is specified, the tool removes debug info which is marked with the tombstone value. <p>That option is enabled by default.</p> </dd>
</dl><dl> 
<dt><b>--odr-deduplication</b></dt> 
<dd>Remove duplicated types (if “One Definition Rule” is supported by source language). Keeps first type definition and removes other definitions, potentially significantly reducing the size of output debug info. <p>That option is enabled by default.</p> </dd>
</dl><dl> 
<dt><b>--help, -h</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><dl> 
<dt><b>--no-garbage-collection</b></dt> 
<dd>Disable <b>--garbage-collection</b>.</dd>
</dl><dl> 
<dt><b>--no-odr-deduplication</b></dt> 
<dd>Disable <b>--odr-deduplication</b>.</dd>
</dl><dl> 
<dt><b>--no-separate-debug-file</b></dt> 
<dd>Disable <b>--separate-debug-file</b>.</dd>
</dl><dl> 
<dt><b>--num-threads=&lt;n&gt;, -j</b></dt> 
<dd>Specifies the maximum number (<i>n</i>) of simultaneous threads to use for processing.</dd>
</dl><dl> 
<dt><b>--separate-debug-file</b></dt> 
<dd>Generate separate file containing output debug info. Using <b>llvm-dwarfutil</b> with that option equals to the following set of commands:</dd>
</dl>
<pre>:program:`llvm-objcopy` --only-keep-debug in-file out-file.debug
:program:`llvm-objcopy` --strip-debug in-file out-file
:program:`llvm-objcopy` --add-gnu-debuglink=out-file.debug out-file
</pre>
<dl> 
<dt><b>--tombstone=&lt;value&gt;</b></dt> 
<dd>&lt;value&gt; can be one of the following values:</dd>
</dl> <ul> <li><i>bfd</i>: zero for all addresses and [1,1] for DWARF v4 (or less) address ranges and exec.</li> <li><i>maxpc</i>: -1 for all addresses and -2 for DWARF v4 (or less) address ranges.</li> <li><i>universal</i>: both <i>bfd</i> and <i>maxpc</i>.</li> <li><i>exec</i>: match with address ranges of executable sections.</li>
</ul>
<p>The value <i>universal</i> is used by default.</p>
<dl> 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose logging. This option disables multi-thread mode.</dd>
</dl><dl> 
<dt><b>--verify</b></dt> 
<dd>Run the DWARF verifier on the output DWARF debug info.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Print the version of this program.</dd>
</dl><h2>SUPPORTED FORMATS</h2>
<p>The following formats are currently supported by <b>llvm-dwarfutil</b>:</p>
<p>ELF</p> <h2>EXIT STATUS</h2>
<p><b>llvm-dwarfutil</b> exits with a non-zero exit code if there is an error. Otherwise, it exits with code 0.</p> <h2>BUGS</h2>
<p>To report bugs, please visit &lt;&lt;https://github.com/llvm/llvm-project/labels/tools:llvm-dwarfutil/&gt;&gt;.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
