---
title: "libinput-debug-tablet-pad(1)"
name: "libinput-debug-tablet-pad"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-debug-tablet-pad/"
description: "libinput-debug-tablet-pad – debug and visualize tablet pad events"
---

<p>libinput-debug-tablet-pad - debug and visualize tablet pad events</p> <h2>SYNOPSIS</h2>
<pre><code>libinput debug-tablet-pad [--help] [options] [/dev/input/event0]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput debug-tablet-pad</b> tool debugs the values of the various buttons and axes on a tablet pad. This is an interactive tool. When executed, the tool will prompt the user to interact with the tablet and display the current value on each available feature.</p>
<p>This is a debugging tool only, its output may change at any time. Do not rely on the output.</p>
<p>This tool usually needs to be run as root to have access to the /dev/input/eventX nodes.</p> <h2>OPTIONS</h2>
<p>If a device node is given, this tool opens that device node. Otherwise, this tool searches for the first node that looks like a tablet and uses that node.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd>
</dl>
<p>Events shown by this tool may not correspond to the events seen by a different user of libinput. This tool initializes a separate context.</p> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
