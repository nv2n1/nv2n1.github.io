---
title: "llvm-stress(1)"
name: "llvm-stress"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-stress/"
description: "llvm-stress – generate random .ll files"
---

<p>llvm-stress – generate random .ll files</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-stress [-size=filesize] [-seed=initialseed]
    [-o=outfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-stress</b> tool is used to generate random <b>.ll</b> files that can be used to test different components of LLVM.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-o filename</b></dt> 
<dd>Specify the output filename.</dd>
</dl><dl> 
<dt><b>-size size</b></dt> 
<dd>Specify the size of the generated <b>.ll</b> file.</dd>
</dl><dl> 
<dt><b>-seed seed</b></dt> 
<dd>Specify the seed to be used for the randomly generated instructions.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-stress</b> returns 0.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
