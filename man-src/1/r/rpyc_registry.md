---
title: "rpyc_registry(1)"
name: "rpyc_registry"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpyc_registry/"
description: "rpyc_registry – RPyC registry"
---

<p>rpyc_registry – RPyC registry</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rpyc_registry</code></td> <td>[<i>options</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>RPyC (pronounced as are-pie-see), or Remote Python Call, is a transparent Python library for symmetrical remote procedure calls, clustering and distributed-computing. RPyC makes use of object-proxying, a technique that employs Python’s dynamic nature, to overcome the physical boundaries between processes and computers, so that remote objects can be manipulated as if they were local.</p>
<p><b>rpyc_registry</b> provides a way for clients to discover running instances of <b>rpyc_classic</b>(1) servers. The following options are available:</p>
<dl> 
<dt><b>--mode</b> <b><i>MODE</i></b>, <b>-m</b> <b><i>MODE</i></b></dt> 
<dd>Choose registry service type. Can be <b>TCP</b> or <b>UDP</b> (the default).</dd> 
<dt><b>--port</b> <b><i>PORT</i></b>, <b>-p</b> <b><i>PORT</i></b></dt> 
<dd>Choose the UDP/TCP listener port for the registry. The default is 18811.</dd> 
<dt><b>--timeout</b> <b><i>SECS</i></b>, <b>-t</b> <b><i>SECS</i></b></dt> 
<dd>Set a timeout after which unresponsive servers will be removed from the registry. The default is 240 seconds.</dd> 
<dt><b>--logfile</b> <b><i>FILE</i></b></dt> 
<dd>Write log to <i>FILE</i>. If not specified, log output is written to <b>stderr</b>.</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Quiet mode. Only errors will be logged.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rpyc_classic</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written for Debian by Timo Röhling and may be used without restriction.</p>
