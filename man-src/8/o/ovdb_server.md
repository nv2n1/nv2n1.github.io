---
title: "ovdb_server(8)"
name: "ovdb_server"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovdb_server/"
description: "ovdb_server – Overview helper server for nnrpd"
---

<p>ovdb_server – Overview helper server for nnrpd</p> <h2>SYNOPSIS</h2>
<pre><code>Use ovdb_init to start ovdb_server</code></pre><h2>DESCRIPTION</h2>
<p>If the <i>readserver</i> parameter in <i>ovdb.conf</i> is true, <b>ovdb_init</b> (if not invoked with the <b>-r</b> flag) will start as many <b>ovdb_server</b> processes as the <i>numrsprocs</i> parameter states.</p>
<p><b>ovdb_server</b> opens the overview database, and accesses it on behalf of the <b>nnrpd</b> reader processes.</p>
<p>To shut down <b>ovdb_server</b>, send a TERM signal to the process ID mentioned in <i>ovdb_server.pid</i> in <i>pathrun</i> (note that the <b>rc.news</b> script already does that if used to shut down INN). The parent process will shut down its children and wait for their exit before exiting itself.</p> <h2>HISTORY</h2>
<p>Written by Heath Kehoe &lt;hakehoe@avalon.net&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-ovdb/">ovdb</a>(5), <a href="/docs/linux/man/8-ovdb_init/">ovdb_init</a>(8), <a href="/docs/linux/man/8-rc-news/">rc.news</a>(8).</p>
