---
title: "libinput-analyze-buttons(1)"
name: "libinput-analyze-buttons"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-analyze-buttons/"
description: "libinput-analyze-buttons – analyze the button states of a recording"
---

<p>libinput-analyze-buttons – analyze the button states of a recording</p> <h2>SYNOPSIS</h2>
<pre><code>libinput analyze buttons [--help] [options] recording.yml</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput analyze buttons</b> tool analyzes a recording made with <b>libinput record</b> and prints information about the button states.</p>
<p>This is a debugging tool only, its output may change at any time. Do not rely on the output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--threshold=&lt;ms&gt;</b></dt> 
<dd>Color any delta time less than the threshold in red.</dd>
</dl> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
