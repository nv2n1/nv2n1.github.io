---
title: "llvm-cgdata(1)"
name: "llvm-cgdata"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-cgdata/"
description: "llvm-cgdata – LLVM CodeGen Data Tool"
---

<p>llvm-cgdata – LLVM CodeGen Data Tool</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-cgdata [commands] [options]
    (&lt;binaries&gt;|&lt;.cgdata&gt;)</code></pre><h2>DESCRIPTION</h2>
<p>The :program:llvm-cgdata utility parses raw codegen data embedded in compiled binary files and merges them into a single .cgdata file. It can also inspect and manipulate .cgdata files. Currently, the tool supports saving and restoring outlined hash trees and stable function maps, allowing for more efficient function outlining and function merging across modules in subsequent compilations. The design is extensible, allowing for the incorporation of additional codegen summaries and optimization techniques.</p> <h2>COMMANDS</h2>
<p>At least one of the following commands are required:</p> <dl> 
<dt><b>--convert</b></dt> 
<dd>Convert a .cgdata file from one format to another.</dd>
</dl><dl> 
<dt><b>--merge</b></dt> 
<dd>Merge multiple raw codgen data in binaries into a single .cgdata file.</dd>
</dl><dl> 
<dt><b>--show</b></dt> 
<dd>Show summary information about a .cgdata file.</dd>
</dl><h2>OPTIONS</h2>
<p><b>llvm-cgdata</b> supports the following options:</p> <dl> 
<dt><b>--format=[text|binary]</b></dt> 
<dd>Specify the format of the output .cgdata file.</dd>
</dl><dl> 
<dt><b>--output=&lt;string&gt;</b></dt> 
<dd>Specify the output file name.</dd>
</dl><dl> 
<dt><b>--cgdata-version</b></dt> 
<dd>Print the version of the llvm-cgdata tool.</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b>To convert a .cgdata file from binary to text format:</b></dt> 
<dd>$ llvm-cgdata –convert –format=text input.cgdata –output=output.data</dd> 
<dt><b>To merge multiple raw codegen data in object files into a single .cgdata file:</b></dt> 
<dd>$ llvm-cgdata –merge file1.o file2.o –output=merged.cgdata</dd> 
<dt><b>To show summary information about a .cgdata file:</b></dt> 
<dd>$ llvm-cgdata –show input.cgdata</dd>
</dl><h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
