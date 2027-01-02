---
title: "lsi-write(1)"
name: "lsi-write"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsi-write/"
description: "lsi-write – Send a message to a slack user or channel."
---

<p>lsi-write – Send a message to a slack user or channel.</p>
 <h2>SYNOPSIS</h2>
<pre><code>lsi-write [OPTIONS] user</code></pre><h2>DESCRIPTION</h2>
<p>Inspired by the classical write, this works more or less in the same way. <br/> It uses the control socket of a localslackirc instance to send messages to a user or channel.</p>
 <h3>Options:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help message and exit.  </dd> 
<dt><b>--control-socket CONTROL_SOCKET</b></dt> 
<dd>If the path to the socket cannot be auto-detected, this option must be used to indicate the path to connect to the control socket. <br/> If there is only one instance running, the control socket will be autodetected and used.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>localslackirc</b>(1),<b>lsi-send</b>(1)</p>

 <h2>WEB</h2>
<p><b>https://codeberg.org/ltworf/localslackirc</b></p>
 <h2>AUTHOR</h2>
<pre>Salvo &quot;LtWorf&quot; Tomaselli &lt;tiposchi@tiscali.it&gt;</pre>
