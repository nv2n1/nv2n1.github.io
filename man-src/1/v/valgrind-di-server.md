---

title: "valgrind-di-server(1)"
name: "valgrind-di-server"
section: "1"
letter: "v"
url: "/docs/linux/man/1-valgrind-di-server/"
description: "valgrind-di-server – Experimental debuginfo server for valgrind"
---

<p>valgrind-di-server – Experimental debuginfo server for valgrind</p> <h2>SYNOPSIS</h2>
<pre><code>valgrind-di-server [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>valgrind-di-server</b> accepts (multiple) connections from <b>valgrind</b> processes that use the <b> --debuginfo-server</b> option on the specified port and serves (compressed) debuginfo files (in chunks) from the current working directory.</p> <h2>OPTIONS</h2>
<p><b>-e --exit-at-zero</b></p>
<p>When the number of connected processes falls back to zero, exit. Without this, it will run forever, that is, until you send it Control-C.</p>
<p><b>--max-connect=INTEGER</b></p>
<p>By default, the server can connect to up to 50 processes. Occasionally, that number is too small. Use this option to provide a different limit. E.g. --max-connect=100.</p>
<p><b>portnumber</b></p>
<p>Changes the port it listens on from the default (1500). The specified port must be in the range 1024 to 65535. The same restriction applies to port numbers specified by the <b>--debuginfo-server</b> option to Valgrind itself.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-valgrind/">valgrind</a>(1), $INSTALL/share/doc/valgrind/html/index.html or http://www.valgrind.org/docs/manual/index.html.</p> <h2>AUTHOR</h2>
<p>Julian Seward.</p>
