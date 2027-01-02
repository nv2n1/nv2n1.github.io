---
title: "sexsend(1)"
name: "sexsend"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sexsend/"
description: "sexsend – send strem via a Stream EXchange (SEX) server"
---

<p>sexsend – send strem via a Stream EXchange (SEX) server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sexsend</code></td> <td>[<i>OPTION</i>]... [<i>SEX-URL</i>/]recipient [<i>stream</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sexsend</b> command. <b>SEX</b> is a network wide UNIX pipe with a relay in between.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>runs sexsend in verbose mode</dd> 
<dt><b>-V</b></dt> 
<dd>show version</dd> 
<dt><b>-t </b><i>timeout</i></dt> 
<dd>timeout in seconds (waiting for recipient)</dd>
</dl>
<p><i>recipient</i> may be &quot;public&quot; or &quot;anonymous&quot; or &quot;.&quot;</p> <h2>EXAMPLE</h2>
<p>tail -f /var/log/syslog | sexsend fex.domain.example/admin log</p> <h2>AUTHOR</h2>
<p>sexsend was written by Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;</p>
<p>This manual page was written by Giuseppe Iuculano &lt;giuseppe@iuculano.it&gt; and Michael Bussmann &lt;debian@mb-net.net&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2014 Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;. License: Perl Artistic</p> <h2>SEE ALSO</h2>
<p>sexget(1), sexxx(1)</p>
