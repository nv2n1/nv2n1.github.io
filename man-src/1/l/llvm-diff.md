---
title: "llvm-diff(1)"
name: "llvm-diff"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-diff/"
description: "llvm-diff – LLVM structural 'diff'"
---

<p>llvm-diff – LLVM structural 'diff'</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-diff [options] module 1 module 2
    [global name …]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-diff</b> compares the structure of two LLVM modules, primarily focusing on differences in function definitions. Insignificant differences, such as changes in the ordering of globals or in the names of local values, are ignored.</p>
<p>An input module will be interpreted as an assembly file if its name ends in ‘.ll’; otherwise it will be read in as a bitcode file.</p>
<p>If a list of global names is given, just the values with those names are compared; otherwise, all global values are compared, and diagnostics are produced for globals which only appear in one module or the other.</p>
<p><b>llvm-diff</b> compares two functions by comparing their basic blocks, beginning with the entry blocks. If the terminators seem to match, then the corresponding successors are compared; otherwise they are ignored. This algorithm is very sensitive to changes in control flow, which tend to stop any downstream changes from being detected.</p>
<p><b>llvm-diff</b> is intended as a debugging tool for writers of LLVM passes and frontends. It does not have a stable output format.</p> <h2>EXIT STATUS</h2>
<p>If <b>llvm-diff</b> finds no differences between the modules, it will exit with 0 and produce no output. Otherwise it will exit with a non-zero value.</p> <h2>BUGS</h2>
<p>Many important differences, like changes in linkage or function attributes, are not diagnosed.</p>
<p>Changes in memory behavior (for example, coalescing loads) can cause massive detected differences in blocks.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
