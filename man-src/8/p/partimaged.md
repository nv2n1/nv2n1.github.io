---
title: "partimaged(8)"
name: "partimaged"
section: "8"
letter: "p"
url: "/docs/linux/man/8-partimaged/"
description: "partimaged – backup/restore partitions server"
---

<p>partimaged – backup/restore partitions server</p> <h2>SYNOPSIS</h2>
<pre><code>partimaged [ -DhLv ] [-r directory] [-p port] [-g loglevel]</code></pre><h2>DESCRIPTION</h2>
<p><b>partimaged</b> can be used to use partimage over the network. Run partimaged on the computer where you want to save image files and run partimage on stations you want to backup.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D --daemon</b></dt> 
<dd>Start server in daemon mode.</dd> 
<dt><b>-h --help</b></dt> 
<dd>Show help</dd> 
<dt><b>-L --nologin</b></dt> 
<dd>Accept only clients with login support disabled. Clients with login support enabled will be refused. This option should be used only if clients ask it.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Show version</dd> 
<dt><b>-p port --port port</b></dt> 
<dd>Give server's listening port.</dd> 
<dt><b>-d directory --dest directory</b></dt> 
<dd>Directory where the images will be stored.</dd> 
<dt><b>-g debuglevel --debug debuglevel</b></dt> 
<dd>Set the debug level to debuglevel (defaults to 1).</dd> 
<dt><b>-r dir --chroot dir</b></dt> 
<dd>Use chroot to improve security.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>partimage(1)</b>, <b>partimagedusers(5),</b> <b>partimaged-passwd(8)</b></p> <h2>DIAGNOSTICS</h2>
<p>You can read options set at compile time running 'partimage -i'.</p> <h2>BUGS</h2>
<p>Refer to BUGS file to read them.</p> <h2>AUTHOR</h2>
<pre>Franck Ladurelle &lt;ladurelf@partimage.org&gt;
Francois Dupoux  &lt;fdupoux@partimage.org&gt;
</pre>
