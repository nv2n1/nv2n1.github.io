---
title: "Fvwm3Command(1)"
name: "fvwm3command"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm3command/"
description: "FvwmCommand – send commands to fvwm3."
---

<p>FvwmCommand – send commands to fvwm3.</p> <h2>SYNOPSIS</h2>
<pre><code>FvwmCommand command</code></pre><h2>DESCRIPTION</h2>
<p>FvwmCommand allows the user to send commands to fvwm3. This is useful for external use from shell-scripts or other languages.</p> <h2>INVOCATION</h2>
<p>FvwmCommand <i>command</i></p> <h2>CONFIGURATION OPTIONS</h2>
<p>FvwmCommand accepts the following command-line arguments:</p>
<p>-c</p>
<p>Read and send commands from stdin</p>
<p>-f <i>filename</i></p>
<p>Use unix socket (<i>filename</i>) to connect to <i>FvwmMFL</i></p>
<p>-i [infolevel]</p>  <pre>0 - default
&gt;0 - print output from FvwmMFL</pre> <p>-d</p>
<p>Print detailed diagnostic messages</p>
<p>-v</p>
<p>Print version number.</p> <h2>AUTHOR</h2>
<p>FvwmCommand is the original work of Miroslav (NsCDE)</p>
