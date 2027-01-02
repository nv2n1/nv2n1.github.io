---
title: "fs_listaliases(1)"
name: "fs_listaliases"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_listaliases/"
description: "fs_listaliases – Displays the current list of aliases for AFS cells"
---

<p>fs_listaliases – Displays the current list of aliases for AFS cells</p> <h2>SYNOPSIS</h2>
<pre><code>fs listaliases [-help]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fs listaliases</b> command shows the list of cell aliases currently in effect, both from <i>CellAlias</i> and created using <b>fs newalias</b>. Cell aliases can only be used when the using a Dynamic Root (the <b>-dynroot</b> option to <b>afsd</b>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If an alias &quot;openafs&quot; exists for the cell &quot;openafs.org&quot;, the output include the following line:</p>

<pre>   Alias openafs for cell openafs.org
</pre> <h2>EXAMPLES</h2>
<p>There is only one way to invoke <b>fs listaliases</b>:</p>

<pre>   % fs listaliases
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>No special privileges are required for this command.</p> <h2>SEE ALSO</h2>
<p><b>afsd</b>(8), <b>CellAlias</b>(5), <b>fs_newalias</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
