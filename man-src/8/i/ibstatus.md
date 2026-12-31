---
title: "ibstatus(8)"
name: "ibstatus"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibstatus/"
description: "ibstatus – query basic status of InfiniBand device(s)"
---

<p>ibstatus - query basic status of InfiniBand device(s)</p> <h2>SYNOPSIS</h2>
<pre><code>ibstatus [-h] [devname[:port]]...</code></pre><h2>DESCRIPTION</h2>
<p>ibstatus is a script which displays basic information obtained from the local IB driver. Output includes LID, SMLID, port state, link width active, and port physical state.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b> show the usage message</p> <dl> 
<dt><b><b>devname</b></b></dt> 
<dd>InfiniBand device name</dd> 
<dt><b><b>portnum</b></b></dt> 
<dd>port number of InfiniBand device</dd>
</dl><h2>EXAMPLES</h2> 
<pre>ibstatus                    # display status of all IB ports
ibstatus mthca1             # status of mthca1 ports
ibstatus mthca1:1 mthca0:2  # show status of specified ports
</pre>
<h2>SEE ALSO</h2>
<p><b>ibstat (8)</b></p> <h2>AUTHOR</h2> <dl> 
<dt><b>Hal Rosenstock</b></dt> 
<dd>&lt; &lt;halr@voltaire.com&gt; &gt;</dd>
</dl>
