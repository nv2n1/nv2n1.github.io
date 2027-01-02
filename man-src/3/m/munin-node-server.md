---
title: "Munin::Node::Server(3)"
name: "munin-node-server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-server/"
description: "Munin::Node::Server – This module implements a Net::Server server for the munin node."
---

<p>Munin::Node::Server – This module implements a Net::Server server for the munin node.</p> <h2>SYNOPSIS</h2>
<pre><code> use Munin::Node::Server;
 Munin::Node::Server-&gt;run(...);</code></pre><p>For arguments to run(), see Net::Server.</p><h2>METHODS</h2> <h3>NET::SERVER &quot;CALLBACKS&quot;</h3>
<dl> 
<dt><b>pre_loop_hook</b></dt> 
<dd>Loads all the plugins (services).</dd> 
<dt><b>request_denied_hook</b></dt> 
<dd>Logs the source of rejected connections.</dd> 
<dt><b>process_request</b></dt> 
<dd>Processes the request.</dd>
</dl>
