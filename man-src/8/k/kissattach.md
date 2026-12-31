---
title: "kissattach(8)"
name: "kissattach"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kissattach/"
description: "kissattach, spattach – Attach a KISS or 6PACK interface"
---

<p>kissattach, spattach – Attach a KISS or 6PACK interface</p> <h2>SYNOPSIS</h2>
<p>kissattach [-b] [-6] [-l] [-m mtu] [-v] [-i inetaddr] tty port [inetaddr]</p><p>spattach [-b] [-6] [-l] [-m mtu] [-v] [-i inetaddr] tty port [inetaddr]</p><h2>DESCRIPTION</h2>
<p>Attach a KISS or a 6PACK interface to what is normally a tty line connected to a TNC in KISS or 6PACK mode. This program will turn itself into a background process. To down an interface send its attach process a SIGTERM.</p>
<p><b>Kissattach</b> takes many of the parameters for the port from the <a href="/docs/linux/man/5-axports/">axports</a>(5) file. If the speed parameter in the file is not equal to zero then it is used for the serial port speed, a zero value means that no speed is set. The paclen parameter is used for the device mtu unless overridden by a value on the command line.</p>
<p>The tty argument will typically be that of a serial port with a KISS or 6PACK TNC attached, although it could be a pseudo tty or a KISS port emulator such as an SCC card. Kissattach supports BSD-style pseudo-terminals as well as the Unix98 pty's. If the tty argument is &quot;/dev/ptmx&quot;, then Unix98 behaviour will automatically take effect. With Unix98 pty's, the slave tty name could not be forseen. That's why kissattach will print the corresponding slave pty name as a separate line on stdout.</p>
<p>The port argument is the name of a port as given in the <a href="/docs/linux/man/5-axports/">axports</a>(5) file.</p>
<p>The optional inetaddr argument is the IP address of the new interface. Some time it was mandatory argument (although due to historical reasons this restriction is lifted if the old -i option is used). But there's really not a need for the interface to have an IP address assigned to.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-6</b></dt> 
<dd>Use the 6PACK line discipline instead of KISS. This is the default if the program is called as spattach so the option is a no-op for spattach.</dd> 
<dt><b>-i inetaddr</b></dt> 
<dd>Set the internet address of the interface. This address may either be a dotted decimal address or a host name. This option is now depreciated and the program will complain about it, though still work.</dd> 
<dt><b>-l</b></dt> 
<dd>Log messages to the system log, the default is not to.</dd> 
<dt><b>-b</b></dt> 
<dd>Allow broadcasts on the interface (default no - because for e.g. samba broadcasts are a pain..)</dd> 
<dt><b>-m mtu</b></dt> 
<dd>Sets the mtu of the interface. If this value is not given then the value is taken from the paclen parameter in axports.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/8-axparms/">axparms</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8).</p> <h2>AUTHOR</h2>
<pre>Alan Cox GW4PTS &lt;alan@cymru.net&gt;
Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</pre>
