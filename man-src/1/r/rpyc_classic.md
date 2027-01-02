---
title: "rpyc_classic(1)"
name: "rpyc_classic"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpyc_classic/"
description: "rpyc_classic – RPyC classic server"
---

<p>rpyc_classic – RPyC classic server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rpyc_classic</code></td> <td>[<i>options</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>RPyC (pronounced as are-pie-see), or Remote Python Call, is a transparent Python library for symmetrical remote procedure calls, clustering and distributed-computing. RPyC makes use of object-proxying, a technique that employs Python’s dynamic nature, to overcome the physical boundaries between processes and computers, so that remote objects can be manipulated as if they were local.</p>
<p><b>rpyc_classic</b> is the server component which enables remote access to the local system. The following options are available:</p>
<dl> 
<dt><b>--mode</b> <b><i>MODE</i></b>, <b>-m</b> <b><i>MODE</i></b></dt> 
<dd>Select mode of operation. One of <b>threaded</b>, <b>forking</b>, <b>stdio</b>, <b>oneshot</b>.</dd> 
<dt><b>--port</b> <b><i>PORT</i></b>, <b>-p</b> <b><i>PORT</i></b></dt> 
<dd>The TCP port which the server listens to. The default is 18812 for unauthenticated instances and 18821 for SSL authenticated ones.</dd> 
<dt><b>--host</b> <b><i>INTERFACE</i></b></dt> 
<dd>Bind to network interface <i>INTERFACE</i>. The default is <b>localhost</b>.</dd> 
<dt><b>--ipv6</b></dt> 
<dd>Enable IPv6.</dd> 
<dt><b>--logfile</b> <b><i>FILE</i></b></dt> 
<dd>Write log to <i>FILE</i>. If not specified, log output is written to <b>stderr</b>.</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Quiet mode. Only errors will be logged.</dd>
</dl> <h3>RPyC Registry</h3>
<p>A server instance can be registered with a running <b>rpyc_registry</b>(1) for automated service discovery by clients:</p>
<dl> 
<dt><b>--registry-type</b> <b><i>TYPE</i></b></dt> 
<dd>Connect to the registry via <b>TCP</b> or <b>UDP</b> (which is the default).</dd> 
<dt><b>--registry-port</b> <b><i>PORT</i></b></dt> 
<dd>Connect to the registry on port <i>PORT</i>. The default is 18811.</dd> 
<dt><b>--registry-host</b> <b><i>HOST</i></b></dt> 
<dd>Connect to the registry at host <i>HOST</i>. This is a required option for TCP registries. If no host is specified for UDP, the server will attempt a broadcast via IP 255.255.255.255 to reach any listening registry in the local network.</dd>
</dl> <h3>SSL Authenticated Mode</h3>
<p>The server supports authentication and authorization via SSL certificates. <b>WARNING:</b> While this mode provides a modest amount of security, there are serious shortcomings such as a missing certificate revocation mechanism. Do not rely on this to expose vital infrastructure to the Internet.</p>
<p>You need to specify the following options to enable this mode:</p>
<dl> 
<dt><b>--ssl-cafile</b> <b><i>FILE</i></b></dt> 
<dd>Read the Certificate Authority (CA) certificate from <i>FILE</i>. The CA is used to determine which client certificates are authorized to connect to the server; only client certificates which have been issued by the CA are accepted. <b>WARNING</b>: If this option is omitted, the server will allow any client to connect, which is probably not what you want.</dd> 
<dt><b>--ssl-certfile</b> <b><i>FILE</i></b></dt> 
<dd>Read the SSL server certificate from <i>FILE</i>. This certificate is presented to connecting clients to let them verify that the server is genuine.</dd> 
<dt><b>--ssl-keyfile</b> <b><i>FILE</i></b></dt> 
<dd>Read the private SSL server key for the server certificate from <i>FILE</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rpyc_registry</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written for Debian by Timo Röhling and may be used without restriction.</p>
