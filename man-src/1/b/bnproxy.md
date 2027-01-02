---
title: "bnproxy(1)"
name: "bnproxy"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bnproxy/"
description: "bnproxy – Battle.net proxy daemon"
---

<p>bnproxy – Battle.net proxy daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bnproxy [-f] [-d dumpfile] [-l logfile] [-p port] [servername [serverport]]</code></pre><h2>DESCRIPTION</h2>
<p><b>bnproxy</b> is a simple daemon which will relay client connections to a Battle.net server like <b>bnetd</b>(1). It has the capability of saving a hexadecimal/ASCII dump of the network records (packets) into a log file. Someday this command might be useful for people playing from behind a NAT firewall.</p>
<p>If no <i>servername</i> is specified, localhost is assumed. If no <i>serverport</i> is specified, 6112 is assumed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d --hexdump</b></dt> 
<dd>Put a hex dump of packets sent and received into the specified file.</dd> 
<dt><b>-f --foreground</b></dt> 
<dd>The server normally acts as a daemon and goes into the background. This forces the server to run in the foreground.</dd> 
<dt><b>-h --help --usage</b></dt> 
<dd>Print server usage information and exit.</dd> 
<dt><b>-l --logfile</b></dt> 
<dd>Put the event log messages into the specified file.</dd> 
<dt><b>-p --port</b></dt> 
<dd>Listen on the specified TCP and UDP port number.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Causes <b>bnproxy</b> to print its version number and exit.</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>The current version is available at:</dt> 

</dl>

<p><i>http://www.bnetd.org/</i></p> <h2>BUGS</h2>
<p>No support for dynamic UDP address determination (SESSIONADDR[12] packets) has been added. Support for multiple clients is broken because the server becomes confused as to which client to relay UDP server traffic to.</p> <h2>SEE ALSO</h2>
<p><b>bnetd</b>(1)</p> <h2>AUTHOR</h2>
<p>Ross Combs (<i>ross@bnetd.org</i>)</p>
