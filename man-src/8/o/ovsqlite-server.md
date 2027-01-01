---
title: "ovsqlite-server(8)"
name: "ovsqlite-server"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovsqlite-server/"
description: "ovsqlite-server – Sole owner of the ovsqlite database"
---

<p>ovsqlite-server – Sole owner of the ovsqlite database</p> <h2>SYNOPSIS</h2>
<pre><code>ovsqlite-server [-d]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ovsqlite-server</b> daemon is the only program that opens the overview SQLite database. It accepts connections from the other parts of INN that want to operate on overview data (<b>innd</b>, <b>nnrpd</b>, <b>expireover</b>, <b>makehistory</b>).</p>
<p>This daemon must therefore be started before any other process can access the overview database. <b>ovsqlite-server</b> is normally invoked automatically by <b>rc.news</b> when starting the news system. It is also stopped automatically by <b>rc.news</b> when stopping the news system.</p>
<p>In case you need to talk to this daemon from Perl, the binary protocol used to communicate with it has been implemented in the &quot;INN::ovsqlite_client&quot; Perl module. See its manual page for more information about its possibilities.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd><b>ovsqlite-server</b> normally puts itself into the background, points its standard output and error to log files, and disassociates itself from the terminal. Using <b>-d</b> prevents all of this, resulting in log messages being written to the standard error output; this is generally useful only for debugging.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>pathetc</i>/ovsqlite.conf</dt> 
<dd>The configuration file. See ovsqlite(5).</dd> 
<dt><i>pathoverview</i>/ovsqlite.db</dt> 
<dd>The SQLite database file.</dd> 
<dt><i>pathrun</i>/ovsqlite.pid</dt> 
<dd>Stores the PID of the server process while it's running.</dd> 
<dt><i>pathrun</i>/ovsqlite.sock</dt> 
<dd>When Unix-domain sockets are available, the server binds its listening socket to this path.</dd> 
<dt><i>pathrun</i>/ovsqlite.port</dt> 
<dd>When Unix-domain sockets <i>aren't</i> available, the server binds its listening socket to a dynamic TCP port on the IPv4 loopback interface and stores the port number in this file.</dd>
</dl> <h2>HISTORY</h2>
<p>Initial implementation of ovsqlite written by Bo Lindbergh &lt;2bfjdsla52kztwejndzdstsxl9athp@gmail.com&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p>INN::ovsqlite_client(3pm), ovsqlite(5), <a href="/docs/linux/man/8-rc-news/">rc.news</a>(8).</p>
