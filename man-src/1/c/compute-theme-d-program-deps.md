---
title: "compute-theme-d-program-deps(1)"
name: "compute-theme-d-program-deps"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compute-theme-d-program-deps/"
description: "compute-theme-d-program-deps – compute Theme-D program dependencies"
---

<p>compute-theme-d-program-deps – compute Theme-D program dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>compute-theme-d-program-deps FILE LIBRARY</code></pre><h2>DESCRIPTION</h2>
<p>Compute make dependencies for monolithically linked Theme-D program <i>FILE</i>. Only dependencies with unit path <i>LIBRARY</i> are included. The unit path is computed from the unit name by dropping the last symbol from the name.</p> <h2>EXAMPLES</h2>
<p>compute-theme-d-program-deps sequence-test.thp examples</p> <h2>SEE ALSO</h2>
<p><b>theme-d-link</b>(1), <b>theme-d-compile</b>(1), <b>compute-theme-d-pcode-deps</b>(1), <b>compute-theme-d-module-deps</b>(1), <b><a href="/docs/linux/man/1-make/">make</a></b>(1), <i>/usr/share/doc/theme-d-doc/theme-d-user-guide.pdf.gz</i></p>
