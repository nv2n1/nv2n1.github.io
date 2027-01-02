---
title: "kitsend(1)"
name: "kitsend"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitsend/"
description: "kitsend – sends distribution kits"
---

<p>kitsend – sends distribution kits</p> <h2>SYNOPSIS</h2>
<pre><code>kitsend [ -hV ] [ kits ] recipients</code></pre><h2>DESCRIPTION</h2>
<p><i>Kitsend</i> sends distribution kits made by <i>makedist</i> to some recipients specified on the command line. If you do not specify any kit list, then all the kits are sent. Otherwise, only the specified kits will be (re)sent.</p>
<p>A kit list may include ranges, <i>1-10</i> specifying kits 1 through 10, and <i>5-</i> meaning kits 5 up to the last one. You may also specify kit numbers by separating them with commas or spaces, and even mix with ranges, such as: <i>1 3 5-7 9</i>.</p>
<p>The <b>-h</b> switch will print out the usage and <b>-V</b> will print the version number.</p> <h2>AUTHOR</h2>
<p>Harlan Stenn &lt;harlan@mumps.pfcs.com&gt;</p> <h2>SEE ALSO</h2>
<p>makedist(1), kitpost(1).</p>
