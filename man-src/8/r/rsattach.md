---
title: "rsattach(8)"
name: "rsattach"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rsattach/"
description: "rsattach – Start a Rose interface"
---

<p>rsattach – Start a Rose interface</p> <h2>SYNOPSIS</h2>
<pre><code>rsattach [-i inetaddr] [-v] port</code></pre><h2>DESCRIPTION</h2>
<p><b>Rsattach</b> takes many of the parameters for the port from the <a href="/docs/linux/man/5-rsports/">rsports</a>(5) file. The port argument is the name of a port as given in the <a href="/docs/linux/man/5-rsports/">rsports</a>(5) file.</p>
<p><b>Rsattach</b> tries to find the free Rose device in the system. The device name checked is rose0. If no free Rose device is available an error is generated and the program terminates.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i inetaddr</b></dt> 
<dd>Set the internet address of the interface. This address may either be a dotted decimal address or a host name.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-rose/">rose</a></b>(4), <b>rsparms</b>(4), <b><a href="/docs/linux/man/5-rsports/">rsports</a></b>(5), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8).</p> <h2>BUGS</h2>
<p>The program can be run many times with the same arguments creating many instances of the same attributes on different devices. Not a good idea.</p> <h2>AUTHOR</h2>
<p>Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</p>
