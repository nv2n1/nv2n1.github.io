---
title: "ircio(1)"
name: "ircio"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ircio/"
description: "ircio – A quaint little program to make irc life PING free"
---

<p>ircio – A quaint little program to make irc life PING free</p> <h2>DESCRIPTION</h2>
<p>This little program connects to the server (given as arg 1) on the given port (given as arg 2). It then accepts input from stdin and sends it to that server. Likewise, it reads stuff sent from the server and sends it to stdout. Simple? Yes, it is. But wait! There's more! It also intercepts server PINGs and automatically responds to them. This frees up the process that starts ircio (such as IRCII) to pause without fear of being pooted off the net.</p> <h2>AUTHOR</h2>
<pre>Michael Sandrof
</pre> <h2>SEE ALSO</h2>
<p><b>ircII</b>(1), <b>ircflush</b>(1)</p>
