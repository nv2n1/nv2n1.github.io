---
title: "secil2tree(8)"
name: "secil2tree"
section: "8"
letter: "s"
url: "/docs/linux/man/8-secil2tree/"
description: "secil2tree – invoke the SELinux Common Intermediate Language (CIL) AST Writer"
---

<p>secil2tree – invoke the SELinux Common Intermediate Language (CIL) AST Writer</p> <h2>SYNOPSIS</h2>
<pre><code>secil2tree [OPTION...] file</code></pre><h2>DESCRIPTION</h2>
<p><i>secil2tree</i> invokes the CIL AST Writer with the specified <i>argument</i>s.</p> <h2>OPTIONS</h2>
<p><b>-o, --output=&lt;file&gt;</b></p>
<p>Write AST to <i>file</i> (default: stdout)</p>
<p><b>-P, --preserve-tunables</b></p>
<p>Treat tunables as booleans.</p>
<p><b>-Q, --qualified-names</b></p>
<p>Allow names containing dots (qualified names). Blocks, blockinherits, blockabstracts, and in-statements will not be allowed.</p>
<p><b>-A, --ast-phase=&lt;phase&gt;</b></p>
<p>Write AST of phase <i>phase</i>. Must be <b>parse</b>, <b>build</b>, or <b>resolve</b>. (default: <b>resolve</b>)</p>
<p><b>-v, --verbose</b></p>
<p>Increment verbosity level.</p>
<p><b>-h, --help</b></p>
<p>Display usage information.</p> <h2>SEE ALSO</h2>
<p><b>secilc</b>(8), <b>secil2conf</b>(8)</p>
<p>HTML documentation describing the CIL language statements is available starting with <i>docs/html/index.html</i>.</p>
<p>PDF documentation describing the CIL language statements is available at: <i>docs/pdf/CIL_Reference_Guide.pdf</i>.</p> <h2>AUTHOR</h2>
<p><b>James Carter</b></p>
