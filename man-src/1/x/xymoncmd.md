---
title: "xymoncmd(1)"
name: "xymoncmd"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xymoncmd/"
description: "xymoncmd – Run a Xymon command with environment set"
---

<p>xymoncmd – Run a Xymon command with environment set</p> <h2>SYNOPSIS</h2>
<pre><code>xymoncmd [--env=ENVFILE COMMAND|--version|--debug]</code></pre><h2>DESCRIPTION</h2>
<p><i>xymoncmd(1)</i> is a utility that can setup the Xymon environment variables as defined in a <i>xymonlaunch(8)</i> compatible environment definition file, and then execute a command with this environment in place. It is mostly used for testing extension scripts or in other situations where you need to run a single command with the environment in place.</p>
<p>The &quot;--env=ENVFILE&quot; option points xymoncmd to the file where the environment definitions are loaded from.</p>
<p>COMMAND is the command to execute after setting up the environment.</p>
<p>If you want to run multiple commands, it is often easiest to just use &quot;sh&quot; as the COMMAND - this gives you a sub-shell with the environment defined globally.</p>
<p>The &quot;--debug&quot; option print out more detail steps of xymoncmd execution.</p>
<p>The &quot;--version&quot; option print out version number of xymoncmd.</p> <h2>SEE ALSO</h2>
<p>xymonlaunch(8), xymon(7)</p>
