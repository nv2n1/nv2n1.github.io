---
title: "wgoto(1)"
name: "wgoto"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wgoto/"
description: "wgoto – Search for and move to an address"
---

<p>wgoto – Search for and move to an address</p> <h2>SYNOPSIS</h2>
<pre><code>wgoto [-v] address</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>If the <b>-v</b> option is present, <i>wgoto</i> prints its version number and date and exits.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>wgoto</i> must be able to connect to a running <i>wily</i>(1).</p>
<p><i>wgoto</i> searches for <i>address</i>. which must be a <i>wily</i>(1) address. If the search is successful, dot is set.</p> <h2>RETURNS</h2>
<p><i>wgoto</i> returns zero if it was able to find the address, otherwise it returns non-zero.</p> <h2>EXAMPLES</h2>
<p>Find the superuser entry in /etc/passwd:</p>
 <pre>wgoto '/etc/passwd:/^root:/'</pre><h2>SEE ALSO</h2>
<p><i>wily</i>(1) <i>wreplace</i>(1) <i>Tag</i>(1)</p> <h2>AUTHOR</h2>
<p>Alan Watson (alan@oldp.nmsu.edu)</p>
