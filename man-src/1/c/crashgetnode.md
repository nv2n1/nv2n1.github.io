---
title: "crashgetnode(1)"
name: "crashgetnode"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crashgetnode/"
description: "crashgetnode – Lookup node in CrashMail nodelist"
---

<p>crashgetnode – Lookup node in CrashMail nodelist</p> <h2>SYNOPSIS</h2>
<pre><code>crashgetnode node [nodelistdir]</code></pre><h2>DESCRIPTION</h2>
<p>Looks up the specified node in the nodelist and prints the information that was found. If no nodelist directory is specified, CrashGetNode uses the path specified in the environment variable CMNODELISTDIR.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>node</i></dt> 
<dd>The node address to be looked up.</dd> 
<dt><i>nodelistdir</i></dt> 
<dd>The directory where the nodelist resides.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>crashmail</b>(1), <b>crashlist</b>(1)</p> <h2>AUTHOR</h2>
<p>CrashMail is written by Johan Billing &lt;billing@df.lth.se&gt;.</p>
<p>This manual page was written by Peter Karlsson &lt;peter@softwolves.pp.se&gt;.</p>
