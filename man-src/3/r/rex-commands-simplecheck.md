---
title: "Rex::Commands::SimpleCheck(3)"
name: "rex-commands-simplecheck"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-simplecheck/"
description: "Rex::Commands::SimpleCheck – Simple tcp/alive checks"
---

<p>Rex::Commands::SimpleCheck – Simple tcp/alive checks</p> <h2>DESCRIPTION</h2>
<p>With this module you can do simple tcp/alive checks.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>SYNOPSIS</h2>
<pre><code> if(is_port_open($remote_host, $port)) {
   print "Port $port is open\n";
 }</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>is_port_open($ip, $port)</h3>
<p>Check if something is listening on port $port of $ip.</p>
