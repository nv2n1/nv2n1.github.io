---
title: "authbind-helper(8)"
name: "authbind-helper"
section: "8"
letter: "a"
url: "/docs/linux/man/8-authbind-helper/"
description: "authbind-helper – helper program to bind sockets to privileged ports without root"
---

<p>authbind-helper – helper program to bind sockets to privileged ports without root</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/authbind/helper addr4-hex port-hex &lt;socket
/usr/lib/authbind/helper addr6-hex port-hex 6 &lt;socket</code></pre><h2>DESCRIPTION</h2>
<p><b>helper</b> is the program used by <b>libauthbind</b>, which is in turn used by <b>authbind</b> to allow programs which do not or should not run as root to bind to low-numbered ports in a controlled way. See <b>authbind</b>(1).</p>
<p>It may also be used standalone, i.e. without assistance from <b>authbind</b>. Its standard input should be a TCP/IP socket, and it should be passed two or three arguments.</p>
<p>The arguments are the address and port number, respectively, to which the caller desires that the socket be bound, and the address family (ommitted for IPv4; the fixed string <b>6</b> for IPv6). <i>addr4-hex</i> and <i>port-hex</i> should be hex strings, <i>without</i> leading <b>0x</b>, of exactly the right length (8 and 4 digits, respectively), being a pair of hex digits for each byte in the address or port number when expressed in host byte order. For example, the port argument is the result of something like <b>sprintf(arg,</b> <b>&quot;%04X&quot;,</b> <b>sin.sin_port)</b>. <i>addr6-hex</i> should be a string of 32 hex digits, being a pair for each byte in the address, in network byte order.</p> <h2>EXIT STATUS</h2>
<p><b>helper</b> will exit with code 0 on success.</p>
<p>If possible, <b>helper</b> will return an appropriate <b>errno</b> value as its exit status. If this is not possible it may exit with status 255 or with an exit status corresponding to <b>ENOSYS</b> (<i>Function not implemented</i>).</p> <h2>ACCESS CONTROL</h2>
<p>See <b>authbind</b>(1) for details of the access control regime implemented by <b>helper</b>.</p> <h2>SEE ALSO</h2>
<p><b>authbind</b>(1), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2)</p> <h2>AUTHOR</h2>
<p><b>authbind</b> and this manpage were written by Ian Jackson. They are Copyright (C)1998,2012 by him and released under the GNU General Public Licence; there is NO WARRANTY. See <b>/usr/doc/authbind/copyright</b> and <b>/usr/doc/copyright/GPL</b> for details.</p>
