---
title: "weston-rdp(7)"
name: "weston-rdp"
section: "7"
letter: "w"
url: "/docs/linux/man/7-weston-rdp/"
description: "weston-rdp – the RDP backend for Weston"
---

<p>weston-rdp – the RDP backend for Weston</p> <h2>SYNOPSIS</h2>
<pre><code>weston --backend=rdp</code></pre><h2>DESCRIPTION</h2>
<p>The RDP backend allows to run a <b>weston</b> environment without the need of specific graphic hardware, or input devices. Users can interact with <b>weston</b> only by connecting using the RDP protocol.</p>
<p>The RDP backend uses FreeRDP to implement the RDP part, it acts as a RDP server listening for incoming connections. It supports different codecs for encoding the graphical content. Depending on what is supported by the RDP client, the backend will encode images using remoteFx codec, NS codec or will fallback to raw bitmapUpdate.</p>
<p>On the security part, the backend supports RDP security or TLS, keys and certificates must be provided to the backend depending on which kind of security is requested. The RDP backend will announce security options based on which files have been given.</p>
<p>The RDP backend is multi-seat aware, so if two clients connect on the backend, they will get their own seat.</p>
 <h2>CONFIGURATION</h2>
<p>The RDP backend uses the following entries from <b>weston.ini</b>.</p> <h3>Section rdp</h3>
<dl> 
<dt><b>refresh-rate</b>=<i>rate</i></dt> 
<dd>Specifies the desktop redraw rate in Hz. If unspecified, the default is 60Hz. Changing this may be useful if you have a faster than 60Hz display, or if you want to reduce updates to reduce network traffic.</dd> 
<dt><b>tls-key</b>=<i>file</i></dt> 
<dd>The file containing the key for doing TLS security. To have TLS security you also need to ship a file containing a certificate.</dd> 
<dt><b>tls-cert</b>=<i>file</i></dt> 
<dd>The file containing the certificate for doing TLS security. To have TLS security you also need to ship a key file.</dd> 
<dt><b>nla-ntlm-db</b>=<i>file</i></dt> 
<dd>The file containing the NTLM credentials used by the NLA (Network Layer Authentication). The entries for this file can be generated using the 'winpr-hash' tool, which is part of FreeRDP. It contains one credential per line. Example for the credential generation: 'winpr-hash -u &lt;user&gt; -d &lt;domain&gt; -p &lt;password&gt; -f sam'.   </dd>
</dl> <h2>OPTIONS</h2>
<p>When the RDP backend is loaded, <b>weston</b> will understand the following additional command line options.</p>
<dl> 
<dt><b>--address=<i>address</i></b></dt> 
<dd>The IP address on which the RDP backend will listen for RDP connections. By default it listens on 0.0.0.0.</dd> 
<dt><b>--port</b>=<i>port</i></dt> 
<dd>The TCP port to listen on for connections, it defaults to 3389.</dd> 
<dt><b>--no-resizeable</b></dt> 
<dd>By default when a client connects on the RDP backend, it will instruct weston to resize to the dimensions of the client's announced resolution. When this option is set, weston will force the client to resize to its own resolution.</dd> 
<dt><b>--no-remotefx-codec</b></dt> 
<dd>The RemoteFX compression codec is enabled by default, but it may be necessary to disable it to work around incompatibilities between implementations. This option may be removed in the future when all known issues are resolved.</dd> 
<dt><b>--rdp4-key</b>=<i>file</i></dt> 
<dd>The file containing the RSA key for doing RDP security. As RDP security is known to be insecure, this option should be avoided in production.</dd> 
<dt><b>--rdp-tls-key</b>=<i>file</i></dt> 
<dd>The file containing the key for doing TLS security. To have TLS security you also need to ship a file containing a certificate.</dd> 
<dt><b>--rdp-tls-cert</b>=<i>file</i></dt> 
<dd>The file containing the certificate for doing TLS security. To have TLS security you also need to ship a key file.</dd> 
<dt><b>--external-listener-fd</b>=<i>fd</i></dt> 
<dd>Specifies a file descriptor inherited from the process that launched weston to be listened on for client connections. Only local (such as AF_VSOCK) sockets should be used, as this will be considered to be a local connection by the RDP backend, and TLS and RDP security will be bypassed.   </dd>
</dl> <h2>Generating cryptographic material for the RDP backend</h2>
<p>To generate a key file to use for RDP security, you need the <b>winpr-makecert</b> utility shipped with FreeRDP:</p>

<pre>$ winpr-makecert -rdp -silent -n rdp-security</pre>
<p>This will create a rdp-security.key file.</p>

<p>You can generate a key and certificate file to use with TLS security using a typical <b>openssl</b> invocations:</p>

<pre>$ openssl genrsa -out tls.key 2048
Generating RSA private key, 2048 bit long modulus
[...]
$ openssl req -new -key tls.key -out tls.csr
[...]
$ openssl x509 -req -days 365 -signkey tls.key -in tls.csr -out tls.crt
[...]</pre>
<p>You will get the tls.key and tls.crt files to use with the RDP backend.</p> <h2>SEE ALSO</h2>
<p><b>weston</b>(1)</p>
