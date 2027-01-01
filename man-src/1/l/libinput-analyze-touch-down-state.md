---
title: "libinput-analyze-touch-down-state(1)"
name: "libinput-analyze-touch-down-state"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-analyze-touch-down-state/"
description: "libinput-analyze-touch-down-state – analyze the touch states"
---

<p>libinput-analyze-touch-down-state – analyze the touch states</p> <h2>SYNOPSIS</h2>
<pre><code>libinput analyze touch-down-state [--help] [options] recording.yml</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput analyze touch-downate</b> tool analyzes a recording made with <b>libinput record</b> and prints &quot;down&quot; state of each touch. This tool aids with the detection of stuck touches.</p>
<p>This is a debugging tool only, its output may change at any time. Do not rely on the output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>--use-st</b></dt> 
<dd>Use the single-touch BTN_TOOL_ bits instead of the slot state. The output will only show the &quot;highest&quot; finger down at any time. For examples, where two fingers are down, only the second slot will be marked as down.</dd>
</dl> <h2>OUTPUT</h2>
<p>An example output for a two-finger alternating sequence below.</p>

<pre>  6.140281 +1062ms: x | x
  7.410377 +1257ms:   | x
  7.420200    +9ms:   |
 11.233108 +3812ms: x | x
 11.245721   +12ms: x | x
 11.850206  +604ms:   |
 13.827740 +1977ms: x |
 13.839723   +11ms: x |
 14.704027  +864ms: x | x
 14.716691   +12ms: x | x</pre><h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
