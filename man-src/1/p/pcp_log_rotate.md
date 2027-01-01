---
title: "pcp_log_rotate(1)"
name: "pcp_log_rotate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_log_rotate/"
description: "pcp_log_rotate – rotates the Pgpool-II's log file"
---

<p>pcp_log_rotate – rotates the Pgpool-II's log file</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_log_rotate [options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_log_rotate</b> rotates the Pgpool-II's log file.</p> <h2>OPTIONS</h2>
<p><b>-s </b><b></b><i>scope</i> <br/> <b>--scope=</b><b></b><i>scope</i></p>
<p>Specifies the breadth of a command's impact.</p><p>The supported command scopes are as follows (The default is &quot;local&quot;):</p>

<p>•c, cluster : rotates the Pgpool-II's log files of all Pgpool-II nodes part of the cluster</p>

<p>•l, local : rotates the Pgpool-II's log file of local Pgpool-II node only</p>
 <p><b>Other options </b></p>
<p>See <b>pcp_common_options</b>(1).</p>
