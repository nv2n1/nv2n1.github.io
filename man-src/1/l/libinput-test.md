---
title: "libinput-test(1)"
name: "libinput-test"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-test/"
description: "libinput-test – test various components of libinput itself"
---

<p>libinput-test – test various components of libinput itself</p> <h2>SYNOPSIS</h2>
<pre><code>libinput test [--help] &lt;feature&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput test</b> tool runs tests against libinput itself. There is usually no need for a user to use this tool, it is provided for distribution vendors. <b>This tool was disabled at build time!</b></p>
<p>This is a testing tool only, its output may change at any time. Do not rely on the output.</p>
<p>This tool may need to be run as root to have access to the /dev/input/eventX nodes and/or create /dev/uinput devices.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd>
</dl> <h2>FEATURES</h2>
<p>Tests that can be run are</p>
<dl> 
<dt><b>suite</b></dt> 
<dd>Run the <b>libinput-test-suite(1).</b> This is the most complete set of tests to run in libinput.</dd> 
<dt><b>utils</b></dt> 
<dd>Run the test suite suite for internal utility functions.</dd>
</dl> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
