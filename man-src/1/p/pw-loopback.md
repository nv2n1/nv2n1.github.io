---
title: "pw-loopback(1)"
name: "pw-loopback"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-loopback/"
description: "pw-loopback – PipeWire loopback client"
---

<p>pw-loopback – PipeWire loopback client</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-loopback [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pw-loopback</i> program is a PipeWire client that uses the PipeWire loopback module to create loopback nodes, with configuration given via the command-line options.</p>
 <h2>OPTIONS</h2>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>-r | --remote=NAME</b></p>
<p>The name of the <i>remote</i> instance to connect to. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-n | --name=NAME</b></p>
<p>Name of the loopback node</p>
<p><b>-g | --group=NAME</b></p>
<p>Name of the loopback node group</p>
<p><b>-c | --channels=NUMBER</b></p>
<p>Number of channels to provide</p>
<p><b>-m | --channel-map=MAP</b></p>
<p>Channel map (default [ FL, FR ])</p>
<p><b>-l | --latency=LATENCY</b></p>
<p>Desired latency in ms</p>
<p><b>-d | --delay=DELAY</b></p>
<p>Added delay in seconds (floating point allowed)</p>
<p><b>-C | --capture=TARGET</b></p>
<p>Target device to capture from</p>
<p><b>-P | --playback=TARGET</b></p>
<p>Target device to play to</p>
<p><b>-i | --capture-props=PROPS</b></p>
<p>Wanted properties of capture node (in JSON)</p>
<p><b>-o | --playback-props=PROPS</b></p>
<p>Wanted properties of playback node (in JSON)</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-cat/">pw-cat</a>(1)</b>, <b><a href="/docs/linux/man/1-pactl/">pactl</a>(1)</b></p>

<p>Other ways to create loopback nodes are adding the loopback module in the configuration of a PipeWire daemon, or loading the loopback module using Pulseaudio commands (pactl load-module module-loopback ...).</p>
