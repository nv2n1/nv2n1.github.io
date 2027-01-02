---
title: "App::Parcimonie::Daemon(3)"
name: "app-parcimonie-daemon"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-parcimonie-daemon/"
description: "App::Parcimonie::Daemon – parcimonie daemon class"
---

<p>App::Parcimonie::Daemon – parcimonie daemon class</p> <h2>SYNOPSIS</h2>
<pre><code>Have a look to bin/parcimonie for a full-blown real life usage example.</code></pre>  <h2>METHODS</h2> <h3>BUILD</h3>
<p>Post-constructor.</p> <h3>run</h3>
<p>Run the daemon infinite loop.</p> <h3>keyserver_defined_on_command_line</h3>
<p>Return true iff a keyserver was passed on the command-line via --gnupg-extra-arg.</p> <h3>iterate</h3>
<p>Arg: long PGP key id (Str). Returns next sleep time (seconds).</p> <h3>record_memory_usage</h3>
<p>Args: a message (Str) indicating when we're run. Records memory usage in the memory_usage attribute, iff. the REPORT_MEMORY_USAGE environment variable is set to a true value.</p>
