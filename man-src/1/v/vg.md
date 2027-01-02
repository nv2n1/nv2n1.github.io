---
title: "vg(1)"
name: "vg"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vg/"
description: "vg – Edit an entry found by the cg script"
---

<p>vg – Edit an entry found by the cg script</p> <h2>SYNOPSIS</h2>
<pre><code>vg [ -l ] number</code></pre><h2>DESCRIPTION</h2>
<p><b>vg </b> is the companion script to cg(1) which fires off an editor to edit an entry found by cg(1). This script is run only with one argument which just be an integer within rage of the output of cg(1), as seen on the far left column. (Such as &quot;vg 0&quot;.) Running it with the <b>-l</b> option edits using the log from the last search.</p> <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt><b>-l </b></dt> 
<dd>Edits from the last search rather than from this terminal</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>${HOME}/.cglast</i></dt> 
<dd>Log file of the last search.</dd> 
<dt><i>${HOME}/.cgvgrc</i></dt> 
<dd>Per-user configuration file (if the defaults are not desirable).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cg</b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-cscope/">cscope</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>vg</b> was written by Joshua Uziel &lt;uzi@uzix.org&gt;.</p>
