---
title: "fs_setcbaddr(1)"
name: "fs_setcbaddr"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_setcbaddr/"
description: "fs_setcbaddr – Configure IP address used for AFS callbacks"
---

<p>fs_setcbaddr – Configure IP address used for AFS callbacks</p> <h2>SYNOPSIS</h2>
<pre><code>fs setcbaddr [-addr &lt;address&gt;] [-help]</code></pre><h2>DESCRIPTION</h2>
<p><b>fs setcbaddr</b> changes the IP address used by the client for callbacks.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-addr</b> &lt;<i>address</i>&gt;]</dt> 
<dd>The new callback address.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>This command produces no output other than error messages.</p> <h2>EXAMPLES</h2>
<pre>   % fs setcbaddr 10.2.4.23
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must be the local superuser.</p> <h2>SEE ALSO</h2>
<p><b>fs</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008. This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Mike Robinson (mike@endpoint.com) for OpenAFS.</p>
