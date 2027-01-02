---
title: "Munin::Node::Configure::Debug(3)"
name: "munin-node-configure-debug"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-configure-debug/"
description: "Munin::Node::Configure::Debug – Prints a debug message in the standard munin-node-configure format."
---

<p>Munin::Node::Configure::Debug – Prints a debug message in the standard munin-node-configure format.</p> <h2>SYNOPSIS</h2>
<pre><code>  DEBUG('This is a debug message');</code></pre><h2>SUBROUTINES</h2>
<dl> 
<dt><b>DEBUG($message)</b></dt> 
<dd>Prints $message in the standard munin-node-configure format (to STDOUT, prefixed with a '#' character), if and only if the DEBUG flag was set in the Config instance. <p>$message should not have a leading '# ', or trailing newline.</p> </dd>
</dl>
