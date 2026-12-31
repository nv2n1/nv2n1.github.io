---

title: "icegridregistry(1)"
name: "icegridregistry"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icegridregistry/"
description: "icegridregistry – The IceGrid registry server."
---

<p>icegridregistry – The IceGrid registry server.</p>
 <h2>SYNOPSIS</h2>
<pre><code>icegridregistry [options] [command...]</code></pre><h2>DESCRIPTION</h2>
<p>The IceGrid registry is a centralized repository of information, including deployed applications and well-known objects. A registry can optionally be collocated with an IceGrid node, which conserves resources and can be convenient during development and testing. The registry server is implemented by the icegridregistry executable. Full documentation for icegridregistry is available online at: <br/> https://docs.zeroc.com/ice/3.8/cpp/icegridregistry</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays a help message.  </dd> 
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
<dd>Start the master registry in read-only mode. <p>TP <b>--initdb-from-replica</b> <b>REPLICA</b> <br/> Initialize the registry database from the given replica.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-icegridadmin/">icegridadmin</a></b>(1), <b>icegriddb</b>(1), <b><a href="/docs/linux/man/1-icegridnode/">icegridnode</a></b>(1)</p>
