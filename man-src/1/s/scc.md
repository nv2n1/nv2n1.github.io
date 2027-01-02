---
title: "scc(1)"
name: "scc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scc/"
description: "scc – command-line interface for sc-controller"
---

<p>scc – command-line interface for sc-controller</p> <h2>SYNOPSIS</h2>
<pre><code>scc &lt;command&gt; [arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>scc</b> is the command-line interface for sc-controller.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>daemon</b></dt> 
<dd>Run scc-daemon with passed parameters.</dd> 
<dt><b>dependency-check</b></dt> 
<dd>Check if all required libraries are installed on this system.</dd> 
<dt><b>gui</b></dt> 
<dd>Run sc-controller (GUI) with passed parameters.</dd> 
<dt><b>info</b></dt> 
<dd>Display basic information about running driver.</dd> 
<dt><b>list-profiles</b></dt> 
<dd>List available profiles.</dd> 
<dt><b>lock-inputs</b></dt> 
<dd>Lock and print pressed buttons, pads and sticks.</dd> 
<dt><b>osd-keyboard</b></dt> 
<dd>Display on-screen keyboard.</dd> 
<dt><b>print-inputs</b></dt> 
<dd>Print pressed buttons, pads and sticks.</dd> 
<dt><b>set-profile</b></dt> 
<dd>Set controller profile.</dd> 
<dt><b>test-evdev</b></dt> 
<dd>Evdev driver test. Displays gamepad inputs using evdev driver.</dd> 
<dt><b>test-hid</b></dt> 
<dd>HID driver test. Displays gamepad inputs using hid driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sc-controller</b>(1), <b>scc-daemon</b>(1)</p>
