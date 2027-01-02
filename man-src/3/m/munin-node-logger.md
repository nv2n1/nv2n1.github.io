---
title: "Munin::Node::Logger(3)"
name: "munin-node-logger"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-logger/"
description: "Munin::Node::Logger – The logger for munin node."
---

<p>Munin::Node::Logger – The logger for munin node.</p> <h2>SYNOPSIS</h2>
<p>Exports a logger() subroutine.</p><pre><code> use Munin::Node::Logger;
 logger("Nice log message");</code></pre><h2>SUBROUTINES</h2>
<dl> 
<dt><b>logger()</b></dt> 
<dd> <pre>  logger($message);
    </pre> <p>Writes $message to STDERR together with the timestamp and process id.</p> </dd>
</dl>
