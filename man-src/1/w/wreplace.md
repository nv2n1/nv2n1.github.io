---
title: "wreplace(1)"
name: "wreplace"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wreplace/"
description: "wreplace – Replace an address with the contents of stdin."
---

<p>wreplace – Replace an address with the contents of stdin.</p> <h2>SYNOPSIS</h2>
<pre><code>Goto [-v] [-c] [-b] address</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>If the <b>-v</b> option is present, <i>Goto</i> prints its version number and date and exits.</dd> 
<dt><b>-c</b></dt> 
<dd>If the <b>-c</b> option is present, <i>wreplace</i> creates the window if necessary.</dd> 
<dt><b>-b</b></dt> 
<dd>If the <b>-b</b> option is present, <i>wreplace</i> sets the backup flag on any windows it creates.</dd> 
<dt><b>-d</b></dt> 

</dl> <h2>DESCRIPTION</h2>
<p><i>wreplace</i> must be able to connect to a running <i>wily</i>(1).</p>
<p><i>wreplace</i> searches for <i>address</i> and replaces it with the contents of the standard input. <i>address</i> must be a valid wily address.</p> <h2>RETURNS</h2>
<p><i>Goto</i> returns zero if it was able to execute the remote goto command, otherwise it returns non-zero. No indication of the success or the failure of the actual search is given.</p> <h2>EXAMPLES</h2>
<p>Create a manifest file:</p>
 <pre>ls | wreplace -c -b MANIFEST:,</pre><h2>SEE ALSO</h2>
<p><i>wily</i>(1) <i>wgoto</i>(1)</p> <h2>AUTHOR</h2>
<p>Alan Watson (alan@oldp.nmsu.edu)</p>
