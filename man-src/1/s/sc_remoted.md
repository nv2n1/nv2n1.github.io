---
title: "sc_remoted(1)"
name: "sc_remoted"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc_remoted/"
description: "sc_remoted – interact with a collection of remotely controlled scamper instances"
---

<p><code>sc_remoted</code> – interact with a collection of remotely controlled scamper instances</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sc_remoted</code></td> <td>[<code>-?46D</code>] [<code>-O</code> <var>options</var>] [<code>-P</code> <var>[ip:]port</var>] [<code>-U</code> <var>directory</var>] [<code>-c</code> <var>tls-certificate</var>] [<code>-p</code> <var>tls-privatekey</var>] [<code>-e</code> <var>pidfile</var>] [<code>-Z</code> <var>zombie-time</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sc_remoted</code> utility provides the ability to connect to a scamper(1) instance running remotely and interact with it by issuing commands and receiving results in warts format. The options are as follows:</p>
<dl> 
<dt><code>-</code>?</dt> 
<dd>prints a list of command line options and a synopsis of each.</dd> 
<dt><code>-D</code></dt> 
<dd>causes <code>sc_remoted</code> to operate as a daemon.</dd> 
<dt><code>-4</code></dt> 
<dd>causes <code>sc_remoted</code> to only listen for IPv4-based connections.</dd> 
<dt><code>-6</code></dt> 
<dd>causes <code>sc_remoted</code> to only listen for IPv6-based connections.</dd> 
<dt><code>-O</code> <var>options</var></dt> 
<dd>allows the behavior of <code>sc_remoted</code> to be further tailored. The current choices for this option are: <ul> <li><b>allowgroup:</b> allow members of the unix domain socket's group to access to the unix domain sockets created by <code>sc_remoted</code></li> <li><b>allowother:</b> allow anyone on the system access to the unix domain sockets created by <code>sc_remoted</code></li> <li><b>debug:</b> print debugging messages</li> <li><b>select:</b> use <a href="/docs/linux/man/2-select/">select</a>(2) with all sockets, rather than epoll(2) or <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2)</li> </ul> </dd> 
<dt><code>-P</code> <var>[ip:]port</var></dt> 
<dd>specifies the IP address and port on the local host where <code>sc_remoted</code> should listen for incoming connections. If an IP address is not specified, <code>sc_remoted</code> will listen on all available IP addresses for incoming connections.</dd> 
<dt><code>-U</code> <var>directory</var></dt> 
<dd>specifies the directory on the local host where unix domain sockets corresponding to remote hosts should be placed.</dd> 
<dt><code>-c</code> <var>tls-certificate</var></dt> 
<dd>specifies the server certificate file in PEM format to advertise to remote scamper(1) instances.</dd> 
<dt><code>-p</code> <var>tls-privatekey</var></dt> 
<dd>specifies the private key file in PEM format that corresponds to the certificate file. This key should have a passphrase. <code>sc_remoted</code> will prompt for the passphrase when starting up.</dd> 
<dt><code>-e</code> <var>pidfile</var></dt> 
<dd>specifies the name of a file to write the process ID to.</dd> 
<dt><code>-Z</code> <var>zombie-time</var></dt> 
<dd>specifies the length of time <code>sc_remoted</code> will retain state for a disconnected scamper(1) instance, allowing it to resume. By default <code>sc_remoted</code> retains state for 15 minutes.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The intended use of the remote control socket built into scamper(1) is as follows. A central server with IP addresses 192.0.2.1 and 2001:db8::1 runs a <code>sc_remoted</code> process listening on a port for remote scamper process, placing control sockets in a specified directory:</p>

<p><code>sc_remoted -P 31337 -U scamper-remote-sockets</code></p>
<p>Then, a remote host with IP address 198.51.100.55 runs scamper and connects to the remote controller:</p>

<p><code>scamper -R 192.0.2.1:31337</code></p>
<p>The <code>sc_remoted</code> process places a unix domain socket in the directory corresponding to the remote process. The name corresponds to the source IP address and port the remote scamper process connected to controller with. If the scamper process used source port 1025, then the unix domain socket's name will be</p>

<p><code>scamper-remote-sockets/198.51.100.55:1025</code></p>
<p>If a second remote host with IP address 2001:db8:1234::1 runs scamper and connects to the remote controller:</p>

<p><code>scamper -R [2001:db8::1]:31337</code></p>
<p>The same <code>sc_remoted</code> process will place another unix domain socket in the directory corresponding to the remote process. If the scamper process used source port 1026, then the unix domain socket's name will be</p>

<p><code>scamper-remote-sockets/2001:db8:1234::1.1026</code></p> <h2>USING TRANSPORT LAYER SECURITY</h2>
<p><code>sc_remoted</code> and scamper support the use of transport layer security (TLS) using OpenSSL to authenticate and encrypt communications between <code>sc_remoted</code> and scamper. To use this support requires a public certificate signed by a certificate authority. Scamper will verify the certificate presented by <code>sc_remoted</code> and disconnect if the certificate presented by <code>sc_remoted</code> cannot be validated.</p>
<p>Generating a certificate that will be accepted by scamper requires you to create a certificate request and pass it for signing to a certificate authority. To generate a private key in file remotepriv.pem, and a request to sign the key in remotereq.pem:</p>

<p><code>openssl req -new -keyout remotepriv.pem -out remotereq.pem</code></p>
<p>and then send the remotereq.pem file to the certificate authority for signing. Do not send remotepriv.pem; that key must remain private to you. When openssl prompts for a passphrase, choose a passphrase that is unique and keep the passphrase secret. When your chosen certificate authority signs your private key, it will return a file which we will call remotecert.pem. Both remotecert.pem and remotepriv.pem are required parameters to <code>sc_remoted</code> to enable TLS support:</p>

<p><code>sc_remoted -P 31337 -U scamper-remote-sockets -c remotecert.pem -p remotepriv.pem</code></p>
<p>and then passing the -O tls option to scamper:</p>

<p><code>scamper -R example.com:31337 -O tls</code></p> <h2>SIGNAL HANDLERS</h2>
<p><code>sc_remoted</code> installs handlers for two signals: SIGINT and SIGHUP. SIGINT causes <code>sc_remoted</code> to exit gracefully. SIGHUP causes <code>sc_remoted</code> to reload the TLS certificate and private key, without interrupting existing TLS connections.</p> <h2>SEE ALSO</h2>
<p>scamper(1), sc_attach(1), sc_wartsdump(1), warts(5), openssl(1)</p> <h2>AUTHORS</h2>
<p><code>sc_remoted</code> was written by Matthew Luckie &lt;mjl@luckie.org.nz&gt;.</p>
