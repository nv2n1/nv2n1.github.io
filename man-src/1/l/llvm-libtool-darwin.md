---
title: "llvm-libtool-darwin(1)"
name: "llvm-libtool-darwin"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-libtool-darwin/"
description: "llvm-libtool-darwin – LLVM tool for creating libraries for Darwin"
---

<p>llvm-libtool-darwin – LLVM tool for creating libraries for Darwin</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-libtool-darwin [options] &lt;input
    files&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-libtool-darwin</b> is a tool for creating static and dynamic libraries for Darwin.</p>
<p>For most scenarios, it works as a drop-in replacement for cctools’ <b>libtool</b>.</p> <h2>OPTIONS</h2>
<p><b>llvm-libtool-darwin</b> supports the following options:</p> <dl> 
<dt><b>-arch_only &lt;architecture&gt;</b></dt> 
<dd>Build a static library only for the specified <i>&lt;architecture&gt;</i> and ignore all other architectures in the files.</dd>
</dl><dl> 
<dt><b>-D</b></dt> 
<dd>Use zero for timestamps and UIDs/GIDs. This is set by default.</dd>
</dl><dl> 
<dt><b>-filelist &lt;listfile[,dirname]&gt;</b></dt> 
<dd>Read input file names from <i>&lt;listfile&gt;</i>. File names are specified in <i>&lt;listfile&gt;</i> one per line, separated only by newlines. Whitespace on a line is assumed to be part of the filename. If the directory name, <i>dirname</i>, is also specified then it is prepended to each file name in the <i>&lt;listfile&gt;</i>.</dd>
</dl><dl> 
<dt><b>-h, -help</b></dt> 
<dd>Show help and usage for this command.</dd>
</dl><dl> 
<dt><b>-l &lt;x&gt;</b></dt> 
<dd>Searches for the library libx.a in the library search path. If the string <i>&lt;x&gt;</i> ends with ‘.o’, then the library ‘x’ is searched for without prepending ‘lib’ or appending ‘.a’. If the library is found, it is added to the list of input files. Otherwise, an error is raised.</dd>
</dl><dl> 
<dt><b>-L &lt;dir&gt;</b></dt> 
<dd>Adds <i>&lt;dir&gt;</i> to the list of directories in which to search for libraries. The directories are searched in the order in which they are specified with <b>-L</b> and before the default search path. The default search path includes directories <i>/lib</i>, <i>/usr/lib</i> and <i>/usr/local/lib</i>.</dd>
</dl><dl> 
<dt><b>-no_warning_for_no_symbols</b></dt> 
<dd>Do not warn about files that have no symbols.</dd>
</dl><dl> 
<dt><b>-warnings_as_errors</b></dt> 
<dd>Produce a non-zero exit status if any warnings are emitted.</dd>
</dl><dl> 
<dt><b>-o &lt;filename&gt;</b></dt> 
<dd>Specify the output file name. Must be specified exactly once.</dd>
</dl><dl> 
<dt><b>-static</b></dt> 
<dd>Produces a static library from the input files.</dd>
</dl><dl> 
<dt><b>-U</b></dt> 
<dd>Use actual timestamps and UIDs/GIDs.</dd>
</dl><dl> 
<dt><b>-V</b></dt> 
<dd>Display the version of this program and perform any operation specified.</dd>
</dl><dl> 
<dt><b>-version</b></dt> 
<dd>Display the version of this program and exit immediately.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-libtool-darwin</b> exits with a non-zero exit code if there is an error. Otherwise, it exits with code 0.</p> <h2>BUGS</h2>
<p>To report bugs, please visit &lt;&lt;https://github.com/llvm/llvm-project/issues/&gt;&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-llvm-ar/">llvm-ar</a>(1) &lt;llvm-ar.html&gt;</b></p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
