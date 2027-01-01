---
title: "function::pnlabel(3)"
name: "function-pnlabel"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-pnlabel/"
description: "function::pnlabel – Returns the label name parsed from the probe name"
---

<p>function::pnlabel – Returns the label name parsed from the probe name</p> <h2>SYNOPSIS</h2>
<pre><code>    pnlabel:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This returns the label name as parsed from the script-level probe point. This function will only work if called directly from the body of a '.label' probe point (i.e. no aliases).</p> <h2>CONTEXT</h2>
<p>The current probe point.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::pn</i>(3stap)</p>
