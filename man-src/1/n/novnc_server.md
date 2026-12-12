---

title: "novnc_server(1)"
name: "novnc_server"
section: "1"
letter: "n"
url: "/docs/linux/man/1-novnc_server/"
description: "novnc_server | noVNC proxy server"
---

<p> novnc_server | noVNC proxy server </p>
<h2>SYNOPSIS</h2>
<p> <code>novnc_server [--listen PORT] [--vnc VNC_HOST:PORT] [--cert CERT]</code> </p>
<p> Starts the WebSockets proxy and a mini-webserver and provides a cut-and-paste URL to go to. </p>
<p>&nbsp;&#8211;listen PORT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Port for proxy/webserver to listen on<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: 6080<br/>
&nbsp;&#8211;vnc VNC_HOST:PORT&nbsp;&nbsp;&nbsp;VNC server host:port proxy target<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: localhost:5900<br/>
&nbsp;&#8211;cert CERT&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Path to combined cert/key file<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: self.pem </p>
<h2>AUTHOR</h2>
<p> Joel Martin (github [at] martintribe.org) </p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-websockify/">websockify</a>(1) </p>
