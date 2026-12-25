---
title: "doveadm-compress-connect(1)"
name: "doveadm-compress-connect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doveadm-compress-connect/"
description: "compress-connect – Establish a compress-aware imap connection"
---

<p><b>compress-connect</b> - Establish a compress-aware imap connection</p> <h2>SYNOPSIS</h2>
<pre><code>doveadm compress-connect host [port]</code></pre><h2>DESCRIPTION</h2>
<p>Connects to a compression-enabled IMAP service at given <i>host:port</i>. <b>doveadm-compress-connect</b> takes care of the compression/decompression, and to switch it on at the appropriate moment when the client sends the IMAP command <b>COMPRESS DEFLATE</b></p> <h2>ARGUMENTS</h2> <ul> <li><i>host</i> - the hostname/ip address to connect to</li> <li><i>port</i> - the port to connect to, 143 by default</li>
</ul>  <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1), RFC 4978</p>
