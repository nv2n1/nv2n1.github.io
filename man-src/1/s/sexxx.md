---
title: "sexxx(1)"
name: "sexxx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sexxx/"
description: "sexxx – send strem via a Stream EXchange (SEX) server"
---

<p>sexxx – send strem via a Stream EXchange (SEX) server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sexsend</code></td> <td>[-v] [-g] [-c] [-u [<i>SEX-URL</i>/]<i>user</i>] [-s <i>stream</i>] [<i>files</i>...]</td> </tr>
</table><table> <tr> <td><code>sexsend</code></td> <td>[-v] [-g] [-u [<i>SEX-URL</i>/]<i>user</i>] [-s <i>stream</i>] | ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sexxx</b> command. <b>SEX</b> is a network wide UNIX pipe with a relay in between.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b></dt> 
<dd>show transfer rate</dd> 
<dt><b>-v</b></dt> 
<dd>runs sexxx in verbose mode</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode</dd> 
<dt><b>-c</b></dt> 
<dd>compress files</dd> 
<dt><b>-u </b><i>SEX-URL/user</i></dt> 
<dd>SEX-URL and user (default: use FEXID/FEXXX)</dd> 
<dt><b>-s </b><i>stream</i></dt> 
<dd>stream name (default: xx)</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>sexxx</b> -s config /etc /usr/local/etc <br/> <b>sexxx</b> &gt; backup.tar</p> <h2>AUTHOR</h2>
<p>sexsend was written by Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;</p>
<p>This manual page was written by Giuseppe Iuculano &lt;giuseppe@iuculano.it&gt; and Michael Bussmann &lt;debian@mb-net.net&gt; for the Debian project (but may be used by others).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2014 Ulli Horlacher &lt;framstag@rus.uni-stuttgart.de&gt;. License: Perl Artistic</p> <h2>SEE ALSO</h2>
<p>sexget(1), sexsend(1)</p>
