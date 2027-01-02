---
title: "awesome-client(1)"
name: "awesome-client"
section: "1"
letter: "a"
url: "/docs/linux/man/1-awesome-client/"
description: "awesome-client – awesome window manager remote execution"
---

<p>awesome-client – awesome window manager remote execution</p> <h2>SYNOPSIS</h2>
<pre><code>awesome-client [-h|--help] [command [command...]]</code></pre><h2>DESCRIPTION</h2>
<p>awesome-client is a remote command line interface to awesome. It communicates with awesome via D-Bus, allowing remote execution of Lua code.</p> <h2>USAGE</h2>
<p>awesome-client reads commands passed on the command line or from standard input and sends them via D-Bus to awesome. If <i>rlwrap</i> is installed, it will be used to provide a readline command line interface.</p>
<p>The <i>awful.remote</i> module has to be loaded if you want this command to work.</p> <h2>EXAMPLES</h2> <pre>$ awesome-client 'return 1+1, &quot;Hello, world&quot;\
   double 2
   string &quot;Hello, world&quot;
# The following does not return anything on the command line,
# but will show a notification.
$ awesome-client '
&gt; naughty = require(&quot;naughty&quot;)
&gt; naughty.notify({
&gt; title=&quot;CLI Notification&quot;,
&gt; text=&quot;This is a notification sent from the command line!&quot;})
&gt; '
# Entering read-eval-print-loop mode
# This mode will send every line to awesome, exactly the same as passing
# multiple commands on the command line.
$ awesome-client
awesome# return 1+1
   double 2
awesome# return 1+1, &quot;Hello, world&quot;
   double 2
   string &quot;Hello, world&quot;
awesome#</pre> <h2>SEE ALSO</h2>
<p>awesome(1) awesomerc(5)</p> <h2>AUTHORS</h2>
<p>Julien Danjou <i></i> &lt;julien@danjou.info&gt;</p> <h2>WWW</h2>
<p><i></i> &lt;https://awesomewm.org&gt;</p>
