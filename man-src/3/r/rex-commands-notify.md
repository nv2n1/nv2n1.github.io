---
title: "Rex::Commands::Notify(3)"
name: "rex-commands-notify"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-notify/"
description: "Rex::Commands::Notify – Notify a resource to execute."
---

<p>Rex::Commands::Notify – Notify a resource to execute.</p> <h2>DESCRIPTION</h2>
<p>This module exports the <b>notify()</b> function.</p> <h2>SYNOPSIS</h2>
<pre><code> notify "run", "extract-archive";
 notify $type, $resource_name;</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>notify($resource_type, $resource_name)</h3>
<p>This function will notify the given $resource_name of the given $resource_type to execute.</p>
