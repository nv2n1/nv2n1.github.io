---
title: "cxref-cc(1)"
name: "cxref-cc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxref-cc/"
description: "cxref-cc – compile and document/cross-reference a C source file"
---

<p>cxref-cc – compile and document/cross-reference a C source file</p> <h2>SYNOPSIS</h2>
<pre><code>cxref-cc filename [ CC-arguments ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cxref-cc</b> is a front-end shell script interface to the cxref C-language documentation and cross-referencing program. The script runs the C compiler first on <b>filename,</b> applying any compiler options provided as <b>CC-arguments.</b> If the compilation succeeds, cxref is then run on <b>filename,</b> taking any options to the cxref program from the special file <b>.cxref</b> in the current working directory. This file must exist for the script to complete successfully.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cxref/">cxref</a></b>(1), <b>cxref-query</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Camm Maguire &lt;camm@enhanced.com&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
