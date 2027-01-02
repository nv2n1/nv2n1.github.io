---
title: "ucspi-proxy(1)"
name: "ucspi-proxy"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ucspi-proxy/"
description: "ucspi-proxy – Copy data between a UCSPI client and server"
---

<p>ucspi-proxy – Copy data between a UCSPI client and server</p> <h2>SYNOPSIS</h2>
<pre><code>ucspi-proxy [ -v ] [ -t TIMEOUT ] [ HOST PORT ]</code></pre><h2>DESCRIPTION</h2>
<p>This program is a simple loop copying data from a UCSPI server (file descriptor 0) to a client, and from a client to a server (FD 1). If either socket closes, <b>ucspi-proxy</b> exits. The other <b>ucspi-proxy-*</b> programs are based on this simple loop and have similar usage.</p>
<p>If <i>HOST</i> and <i>PORT</i> are given on the command line, <b>ucspi-proxy</b> will make a TCP connection with the given parameters. If neither are present, <b>ucspi-proxy</b> will use file descriptor 6 for the client socket, as provided by UCSPI client programs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-l MAXLINE</i></dt> 
<dd>The maximum length of lines (from either server or client) to copy to the log. Defaults to 64.</dd> 
<dt><i>-t TIMEOUT</i></dt> 
<dd>When making an connection, <b>ucspi-proxy</b> will wait a maximum of <i>TIMEOUT</i> seconds before giving up. Defaults to 30.</dd> 
<dt><i>-v</i></dt> 
<dd>Print messages about errors and byte counts. Without this option, <b>ucspi-proxy</b> is silent.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Exits 0 if a normal end of file was reached on one of the sockets. Otherwise it exits 1.</p> <h2>SEE ALSO</h2>
<p>ucspi-unix, ucspi-tcp</p>
