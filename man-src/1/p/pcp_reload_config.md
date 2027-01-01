---
title: "pcp_reload_config(1)"
name: "pcp_reload_config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_reload_config/"
description: "pcp_reload_config – reload pgpool-II config file"
---

<p>pcp_reload_config – reload pgpool-II config file</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_reload_config [options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_reload_config</b> reload Pgpool-II config file.</p> <h2>OPTIONS</h2>
<p><b>-s </b><b></b><i>scope</i> <br/> <b>--scope=</b><b></b><i>scope</i></p>
<p>Specifies the breadth of a command's impact.</p><p>The supported command scopes are as follows (The default is &quot;local&quot;):</p>

<p>•c, cluster : reload config files of all Pgpool-II nodes part of the cluster</p>

<p>•l, local : reload config file of local Pgpool-II node only</p>
 <p><b>Other options </b></p>
<p>See <b>pcp_common_options</b>(1).</p>
