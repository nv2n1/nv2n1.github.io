---
title: "bup-web(1)"
name: "bup-web"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-web/"
description: "bup-web – Start web server to browse bup repositiory"
---

<p>bup-web – Start web server to browse bup repositiory</p> <h2>SYNOPSIS</h2>
<p>bup web [[hostname]:port]</p><p>bup web unix://path</p><h2>DESCRIPTION</h2>
<p>bup web starts a web server that can browse bup repositories. The file hierarchy is the same as that shown by bup-fuse(1), bup-ls(1) and bup-ftp(1).</p>
<p>hostname and port default to 127.0.0.1 and 8080, respectively, and hence bup web will only offer up the web server to locally running clients. If you’d like to expose the web server to anyone on your network (dangerous!) you can omit the bind address to bind to all available interfaces: :8080.</p>
<p>When unix://path is specified, the server will listen on the filesystem socket at path rather than a network socket.</p>
<p>A SIGTERM signal may be sent to the server to request an orderly shutdown.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--human-readable</dt> 
<dd>display human readable file sizes (i.e. 3.9K, 4.7M)</dd> 
<dt>--browser</dt> 
<dd>open the site in the default browser</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ bup web
Serving HTTP on 127.0.0.1:8080...
^C
Interrupted.
$ bup web :8080
Serving HTTP on 0.0.0.0:8080...
^C
Interrupted.
$ bup web unix://socket &amp;
Serving HTTP on filesystem socket 'socket'
$ curl --unix-socket ./socket http://localhost/
$ fg
bup web unix://socket
^C
Interrupted.
$ bup web &amp;
[1] 30980
Serving HTTP on 127.0.0.1:8080...
$ kill -s TERM 30980
Shutdown requested
$ wait 30980
$ echo $?
0
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-fuse(1), bup-ls(1), bup-ftp(1), bup-restore(1), <a href="/docs/linux/man/1-kill/">kill</a>(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Joe Beda <a href="mailto:jbeda@gmail.com">jbeda@gmail.com</a>.</p>
