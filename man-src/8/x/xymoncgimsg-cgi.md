---
title: "xymoncgimsg.cgi(8)"
name: "xymoncgimsg-cgi"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xymoncgimsg-cgi/"
description: "xymoncgimsg.cgi – CGI utility used for proxying Xymon data over HTTP"
---

<p>xymoncgimsg.cgi – CGI utility used for proxying Xymon data over HTTP</p> <h2>SYNOPSIS</h2>
<pre><code>xymoncgimsg.cgi</code></pre><h2>DESCRIPTION</h2>
<p><i>xymoncgimsg.cgi(8)</i> is the server-side utility receiving Xymon messages sent by the <i>xymon(1)</i> utility over an HTTP transport. The <b>xymon</b> utility normally sends data over a dedicated TCP protocol, but it may use HTTP to go through proxies or through restrictive firewalls. In that case, the webserver must have this CGI utility installed, which takes care of receiving the message via HTTP, and forwards it to a local Xymon server through the normal Xymon transport.</p>
<p>The CGI expects to be invoked from an HTTP &quot;POST&quot; request, with the POST-data being the status-message. <b>xymoncgimsg.cgi</b> simply collects all of the POST data, and send it off as a message to the Xymon daemon running on IP 127.0.0.1. This destination IP currently cannot be changed.</p>
<p>The CGI will return any output provided by the Xymon daemon back to the requestor as the response to the HTTP POST, so this allows for all normal Xymon commands to work.</p>
 <h2>SECURITY</h2>
<p><b>xymoncgimsg.cgi</b> will only send data to a Xymon server through the loopback interface, i.e. IP-address 127.0.0.1.</p>
<p>Access to the CGI should be restricted through webserver access controls, since the CGI provides no authentication at all to validate incoming messages.</p>
<p>If possible, consider using the <i>xymonproxy(8)</i> utility instead for native proxying of Xymon data between networks.</p>
 <h2>SEE ALSO</h2>
<p>xymon(1), xymonproxy(8), xymon(7)</p>
