---
title: "weston-vnc(7)"
name: "weston-vnc"
section: "7"
letter: "w"
url: "/docs/linux/man/7-weston-vnc/"
description: "weston-vnc – the VNC backend for Weston"
---

<p>weston-vnc – the VNC backend for Weston</p> <h2>SYNOPSIS</h2>
<pre><code>weston --backend=vnc</code></pre><h2>DESCRIPTION</h2>
<p>The VNC backend allows to run a <b>weston</b> environment without the need of specific graphic hardware, or input devices. Users can interact with <b>weston</b> only by connecting using the remote framebuffer protocol (RFB).</p>
<p>The VNC backend uses Neat VNC to implement the VNC part, it acts as a VNC server listening for incoming connections. It supports different encodings for encoding the graphical content, depending on what is supported by the VNC client.</p>
<p>The VNC backend is not multi-seat aware, so if a second client connects to the backend, the first client will be disconnected.</p>
<p>The VNC client has to authenticate as the user running weston. This requires a PAM configuration file <b>/etc/pam.d/weston-remote-access</b>.</p>
 <h2>CONFIGURATION</h2>
<p>The VNC backend uses the following entries from <b>weston.ini</b>.</p> <h3>Section vnc</h3>
<dl> 
<dt><b>refresh-rate</b>=<i>rate</i></dt> 
<dd>Specifies the desktop redraw rate in Hz. If unspecified, the default is 60Hz. Changing this may be useful if you have a faster than 60Hz display, or if you want to reduce updates to reduce network traffic.</dd> 
<dt><b>tls-key</b>=<i>file</i></dt> 
<dd>The file containing the key for doing TLS security. To have TLS security you also need to ship a file containing a certificate.</dd> 
<dt><b>tls-cert</b>=<i>file</i></dt> 
<dd>The file containing the certificate for doing TLS security. To have TLS security you also need to ship a key file.  </dd>
</dl> <h3>Section output</h3>
<dl> 
<dt><b>name</b>=<i>vnc</i></dt> 
<dd>The name <b>vnc</b> is used to identify the VNC output.</dd> 
<dt><b>mode</b>=<i>width</i><b>x</b><i>height</i></dt> 
<dd>Specifies the (initial) size for the output.</dd> 
<dt><b>resizeable</b>=<i>boolean</i></dt> 
<dd>Specifies whether the VNC client is allowed to resize the output.  </dd>
</dl> <h2>OPTIONS</h2>
<p>When the VNC backend is loaded, <b>weston</b> will understand the following additional command line options.</p>
<dl> 
<dt><b>--address=<i>address</i></b></dt> 
<dd>The IP address on which the VNC backend will listen for VNC connections. By default it listens on 0.0.0.0.</dd> 
<dt><b>--width=<i>width</i></b></dt> 
<dd>The width of the framebuffer. It defaults to 640.</dd> 
<dt><b>--height=<i>height</i></b></dt> 
<dd>The height of the framebuffer. It defaults to 480.</dd> 
<dt><b>--port</b>=<i>port</i></dt> 
<dd>The TCP port to listen on for connections. It defaults to 5900.</dd> 
<dt><b>--vnc-tls-key</b>=<i>file</i></dt> 
<dd>The file containing the key for doing TLS security. To have TLS security you also need to ship a file containing a certificate.</dd> 
<dt><b>--vnc-tls-cert</b>=<i>file</i></dt> 
<dd>The file containing the certificate for doing TLS security. To have TLS security you also need to ship a key file.</dd> 
<dt><b>--disable-transport-layer-security</b></dt> 
<dd>Disable Transport Layer Security. If specified, VNC will be enabled with password-only authentication. This option is not recommended, as it creates security risk.   </dd>
</dl> <h2>Generating cryptographic material for the VNC backend</h2>
<p>You can generate a key and certificate file to use with TLS security using typical <b>openssl</b> invocations:</p>

<pre>$ openssl genrsa -out tls.key 2048
Generating RSA private key, 2048 bit long modulus
[...]
$ openssl req -new -key tls.key -out tls.csr
[...]
$ openssl x509 -req -days 365 -signkey tls.key -in tls.csr -out tls.crt
[...]</pre>
<p>You will get the tls.key and tls.crt files to use with the VNC backend.</p> <h2>SEE ALSO</h2>
<p><b>weston</b>(1)</p>
