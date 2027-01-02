---
title: "wserv(1)"
name: "wserv"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wserv/"
description: "wserv – little program to be a pipe between a screen or xterm window to the calling ircII process"
---

<p>wserv – little program to be a pipe between a screen or xterm window to the calling ircII process</p> <h2>SYNOPSIS</h2>
<pre><code>wserv [/path/to/socket] [/path/to/control]</code></pre><h2>DESCRIPTION</h2>
<p>Works by opening up the unix domain socket that ircII bind's before calling wserv, and which ircII also deleted after the connection has been made</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[ /path/to/socket ]</b></dt> 
 
<dt><b>[ /path/to/control ]</b></dt> 

</dl> <h2>AUTHOR</h2>
<pre>Michael Sandrof
</pre> <h2>SEE ALSO</h2>
<p><b>ircII</b>(1), <b>irc</b>(1)</p>
