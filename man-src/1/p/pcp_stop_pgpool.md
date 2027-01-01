---
title: "pcp_stop_pgpool(1)"
name: "pcp_stop_pgpool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_stop_pgpool/"
description: "pcp_stop_pgpool – terminates the Pgpool-II process"
---

<p>pcp_stop_pgpool – terminates the Pgpool-II process</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_stop_pgpool [options...] [mode]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_stop_pgpool</b> terminates the Pgpool-II process.</p> <h2>OPTIONS</h2>
<p><b>-m </b><b></b><i>mode</i> <br/> <b>--mode=</b><b></b><i>mode</i></p>
<p>Shutdown mode for terminating the Pgpool-II process.</p><p>The available modes are as follows (The default is &quot;smart&quot;):</p>

<p>•s, smart : smart mode</p>

<p>•f, fast : fast mode</p>

<p>•i, immediate : immediate mode</p>
<p>Regarding the meaning of each mode, please refer to <b><a href="/docs/linux/man/8-pgpool/">pgpool</a></b>(8) manual.</p> <p><b>-s </b><b></b><i>scope</i> <br/> <b>--scope=</b><b></b><i>scope</i></p>
<p>Specifies the breadth of a command's impact.</p><p>The supported command scopes are as follows (The default is &quot;local&quot;):</p>

<p>•c, cluster : terminates all Pgpool-II nodes part of the cluster</p>

<p>•l, local : terminates local Pgpool-II node only</p>
 <p><b>Other options </b></p>
<p>See <b>pcp_common_options</b>(1).</p>
