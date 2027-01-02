---
title: "secilcheck(8)"
name: "secilcheck"
section: "8"
letter: "s"
url: "/docs/linux/man/8-secilcheck/"
description: "secilcheck – invoke the CIL neverallow checker"
---

<p>secilcheck – invoke the CIL neverallow checker</p> <h2>SYNOPSIS</h2>
<pre><code>secilcheck [OPTION...] binary file...</code></pre><h2>DESCRIPTION</h2>
<p><i>secilcheck</i> invokes the CIL neverallow checker with specified <i>argument</i>s.</p> <h2>OPTIONS</h2>
<p><b>-Q, --qualified-names</b></p>
<p>Allow names containing dots (qualified names). Blocks, blockinherits, blockabstracts, and in-statements will not be allowed.</p>
<p><b>-m, --multiple-decls</b></p>
<p>Allow some statements to be re-declared.</p>
<p><b>-v, --verbose</b></p>
<p>Increment verbosity level.</p>
<p><b>-h, --help</b></p>
<p>Display usage information.</p> <h2>SEE ALSO</h2>
<p><b>secilc</b>(8), <b>secil2tree</b>(8), <b>secil2conf</b>(8)</p>
<p>HTML documentation describing the CIL language statements is available starting with <i>docs/html/index.html</i>.</p>
<p>PDF documentation describing the CIL language statements is available at: <i>docs/pdf/CIL_Reference_Guide.pdf</i>.</p> <h2>AUTHOR</h2>
<p><b>James Carter</b></p>
