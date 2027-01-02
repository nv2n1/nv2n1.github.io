---
title: "compute-theme-d-pcode-deps(1)"
name: "compute-theme-d-pcode-deps"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compute-theme-d-pcode-deps/"
description: "compute-theme-d-pcode-deps – compute Theme-D unit dependencies"
---

<p>compute-theme-d-pcode-deps – compute Theme-D unit dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>compute-theme-d-pcode-deps FILE LIBRARY</code></pre><h2>DESCRIPTION</h2>
<p>Compute the pseudocode make dependencies for Theme-D unit <i>FILE</i>. Only dependencies with unit path <i>LIBRARY</i> are included. The unit path is computed from the unit name by dropping the last symbol from the name.</p> <h2>EXAMPLES</h2>
<p>compute-theme-d-pcode-deps list-utilities.thb standard-library</p> <h2>SEE ALSO</h2>
<p><b>theme-d-link</b>(1), <b>theme-d-compile</b>(1), <b>compute-theme-d-module-deps</b>(1), <b>compute-theme-d-program-deps</b>(1), <b><a href="/docs/linux/man/1-make/">make</a></b>(1), <i>/usr/share/doc/theme-d-doc/theme-d-user-guide.pdf.gz</i></p>
