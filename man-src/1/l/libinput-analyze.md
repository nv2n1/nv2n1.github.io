---
title: "libinput-analyze(1)"
name: "libinput-analyze"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-analyze/"
description: "libinput-analyze – analyze device data"
---

<p>libinput-analyze – analyze device data</p> <h2>SYNOPSIS</h2>
<pre><code>libinput analyze [--help] &lt;feature&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput analyze</b> tool analyzes device data. Depending on what is to be analyzed, this tool may not create a libinput context.</p>
<p>This is a debugging tool only, its output may change at any time. Do not rely on the output.</p>
<p>This tool may need to be run as root to have access to the /dev/input/eventX nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd>
</dl> <h2>FEATURES</h2>
<p>Features that can be analyzed include</p>
<dl> 
<dt><b>libinput-analyze-buttons(1)</b></dt> 
<dd>analyze the button states of a recording</dd> 
<dt><b>libinput-analyze-per-slot-delta(1)</b></dt> 
<dd>analyze the delta per event per slot</dd> 
<dt><b>libinput-analyze-recording(1)</b></dt> 
<dd>analyze a recording made with <b><a href="/docs/linux/man/1-libinput-record/">libinput-record</a>(1)</b></dd> 
<dt><b>libinput-analyze-touch-down-state(1)</b></dt> 
<dd>analyze the state of each touch in a recording</dd>
</dl> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
