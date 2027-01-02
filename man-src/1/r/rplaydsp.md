---
title: "rplaydsp(1)"
name: "rplaydsp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rplaydsp/"
description: "rplaydsp – intercept data bound for /dev/dsp and route it to rplayd"
---

<p>rplaydsp – intercept data bound for /dev/dsp and route it to rplayd</p> <h2>SYNOPSIS</h2>
<pre><code>rplaydsp command [command arguments]</code></pre><h2>DESCRIPTION</h2>
<p>rplaydsp allows sound tools to interact with rplayd without having been coded to do so. Any program that writes data to /dev/dsp should work with rplaydsp.</p>
<p>The following environment variables can be used to modify the default behavior of rplaydsp.</p>
<p>RPLAY_HOST: By default, rplaydsp talks to the local rplayd. If you need the output to go somewhere else, then set RPLAY_HOST to the remote hostname or ip address.</p>
<p>DEVRPLAY_SOUND: Sounds can be named under rplayd, the default name used by rplaydsp is 'devrplay'. Use this variable to control the name of the sound.</p>
<p>DEVRPLAY_INFO: If your sound isn't the &quot;standard&quot; wav format and speed, you can set this variable so that rplayd grok the sound. An example value for a .au file is: <br/> input-info=ulinear8,8000,1,1,little-endian</p>
<p>DEVRPLAY_OPTS: Set this variable to pass a generic set of RPTP options to rplayd.</p>
 <h2>EXAMPLES</h2>
<p>rplaydsp realplayer http://www.example.com/foo.ram</p> <h2>SEE ALSO</h2>
<p><i>rplayd</i>(8), <i>rplay</i>(1)</p>
