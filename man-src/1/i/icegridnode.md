---

title: "icegridnode(1)"
name: "icegridnode"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icegridnode/"
description: "icegridnode – The IceGrid node server."
---

<p>icegridnode – The IceGrid node server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>icegridnode [options]</code></pre><h2>DESCRIPTION</h2>
<p>An IceGrid node is a process that activates, monitors, and deactivates registered server processes. You can run any number of nodes in a domain, but typically there is one node per host. A node must be running on each host on which servers are activated automatically, and nodes cannot run without an IceGrid registry. The IceGrid node server is implemented by the icegridnode executable. If you wish to run a registry and node in one process, icegridnode is the executable you must use. Full documentation for icegridnode is available online at: <br/> https://docs.zeroc.com/ice/3.8/cpp/icegridnode</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help message.  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays the Ice version.  </dd> 
<dt><b>--daemon</b></dt> 
<dd>Run as a daemon.  </dd> 
<dt><b>--pidfile</b> <b>FILE</b></dt> 
<dd>Write process ID into FILE.  </dd> 
<dt><b>--noclose</b></dt> 
<dd>Do not close open file descriptors.  </dd> 
<dt><b>--nochdir</b></dt> 
<dd>Do not change the current working directory.  </dd> 
<dt><b>--readonly</b></dt> 
<dd>Start the collocated master registry in read-only mode.  </dd> 
<dt><b>--initdb-from-replica</b> <b>REPLICA</b></dt> 
<dd>Initialize the collocated registry database from the given replica.  </dd> 
<dt><b>--deploy</b> <b>DESCRIPTOR</b> <b>[TARGET1</b> <b>[TARGET2</b> <b>...]]</b></dt> 
<dd>Add or update descriptor in file DESCRIPTOR, with optional targets.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-icegridadmin/">icegridadmin</a></b>(1), <b>icegriddb</b>(1), <b><a href="/docs/linux/man/1-icegridregistry/">icegridregistry</a></b>(1)</p>
