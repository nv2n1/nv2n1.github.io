---
title: "ovdb_monitor(8)"
name: "ovdb_monitor"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovdb_monitor/"
description: "ovdb_monitor – Database maintenance"
---

<p>ovdb_monitor – Database maintenance</p> <h2>SYNOPSIS</h2>
<pre><code>Use ovdb_init to start ovdb_monitor</code></pre><h2>DESCRIPTION</h2>
<p>When started (normally by <b>ovdb_init</b> that is invoked by <b>rc.news</b>), <b>ovdb_monitor</b> forks three processes that perform routine database maintenance tasks. These are transaction checkpointing (every 30 seconds), deadlock detection (every 30 seconds), and transaction log removal (every 45 seconds).</p>
<p>The process ID of the parent is written to <i>ovdb_monitor.pid</i> in the <i>pathrun</i> directory. This PID is used by other INN commands to verify that <b>ovdb_monitor</b> is running.</p>
<p>To shut down <b>ovdb_monitor</b>, send a TERM signal to the process ID in <i>ovdb_monitor.pid</i>. The parent process will shut down the three children and wait for their exit before exiting itself. Note that when running the &quot;rc.news stop&quot; command to stop the news system, <b>rc.news</b> automatically takes care of stopping <b>ovdb_monitor</b>.</p> <h2>HISTORY</h2>
<p>Written by Heath Kehoe &lt;hakehoe@avalon.net&gt; for InterNetNews.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-ovdb/">ovdb</a>(5), <a href="/docs/linux/man/8-ovdb_init/">ovdb_init</a>(8), <a href="/docs/linux/man/8-rc-news/">rc.news</a>(8).</p>
