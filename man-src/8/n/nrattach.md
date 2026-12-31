---
title: "nrattach(8)"
name: "nrattach"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nrattach/"
description: "nrattach – Start a NET/ROM interface"
---

<p>nrattach – Start a NET/ROM interface</p> <h2>SYNOPSIS</h2>
<pre><code>nrattach [-i inetaddr] [-m mtu] [-v] port</code></pre><h2>DESCRIPTION</h2>
<p><b>Nrattach</b> takes many of the parameters for the port from the <a href="/docs/linux/man/5-nrports/">nrports</a>(5) file. The paclen parameter is used for the device mtu unless overridden by a value on the command line. The port argument is the name of a port as given in the <a href="/docs/linux/man/5-nrports/">nrports</a>(5) file.</p>
<p><b>Nrattach</b> tries to find the first free NET/ROM device in the system. The devices checked are nr0, nr1, nr2 and nr3 in that order. If no free NET/ROM device is available an error is generated and the program terminates.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i inetaddr</b></dt> 
<dd>Set the internet address of the interface. This address may either be a dotted decimal address or a host name.</dd> 
<dt><b>-m mtu</b></dt> 
<dd>Sets the mtu of the interface. If this value is not given then the value is taken from the paclen parameter in nrports.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b>nrparms</b>(4), <b><a href="/docs/linux/man/5-nrports/">nrports</a></b>(5), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8).</p> <h2>BUGS</h2>
<p>The program can be run many times with the same arguments creating many instances of the same attributes on different devices. Not a good idea.</p> <h2>AUTHOR</h2>
<p>Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</p>
