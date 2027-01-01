---
title: "astman(1)"
name: "astman"
section: "1"
letter: "a"
url: "/docs/linux/man/1-astman/"
description: "astman – a client to asterisk's manager interface"
---

<p><b>astman</b> -- a client to asterisk's manager interface</p> <h2>SYNOPSIS</h2>
<pre><code>astman hostname</code></pre><h2>DESCRIPTION</h2>
<p><b>astman</b> This program is a full-screen (terminal) client for Asterisk's manager interface.</p>
 <h2>OPTIONS</h2>
<p><b>hostname</b></p>
<p>The host name or IP address to connect to (TCP port 5038). If astman fails to connect it will exit immediately.</p>
 <h2>USAGE</h2>
<p>If <b>astman</b> has successfully cunnected to the manager port it will prompt the user for a username and a secret (password) for the manager interface on the remote Asterisk manager interface. It will then be able to report existing channels (calls). You will then be able to redirect calls to or terminate them.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-asterisk/">asterisk</a>(8)</p>
<p>http://www.voip-info.org/wiki-Asterisk+astman</p>
 <h2>BUGS</h2>
<p>The hostname does not default to localhost.</p>
<p>Impossible to use a port other than 5038.</p>
<p>The username and password cannot be defined from the command-line.</p>
<p>I mean, what's the point in a man page if the syntax is so simple?</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt; Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
