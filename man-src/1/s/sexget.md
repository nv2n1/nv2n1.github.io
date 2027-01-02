---
title: "sexget(1)"
name: "sexget"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sexget/"
description: "sexget – receive stream from a Stream EXchange (SEX) server"
---

<p>sexget – receive stream from a Stream EXchange (SEX) server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sexget</code></td> <td>[<i>OPTION</i>]... [[<i>SEX-URL</i>/]<i>user</i>:<i>ID</i>] [<i>stream</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sexget</b> command. <b>SEX</b> is a network wide UNIX pipe with a relay in between.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b></dt> 
<dd>show transfer rate</dd> 
<dt><b>-v</b></dt> 
<dd>runs sexget in verbose mode</dd> 
<dt><b>-V</b></dt> 
<dd>show version</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>user:ID</b></dt> 
<dd>ID may be &quot;public&quot; or user:ID may be &quot;anonymous&quot;</dd>
</dl> <h2>EXAMPLES</h2>
<p>sexget log | grep kernel</p> <h2>AUTHOR</h2>
<p>sexget was written by Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;</p>
<p>This manual page was written by Giuseppe Iuculano &lt;giuseppe@iuculano.it&gt; and Michael Bussmann &lt;debian@mb-net.net&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2014 Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;. License: Perl Artistic</p> <h2>SEE ALSO</h2>
<p>sexsend(1)</p>
