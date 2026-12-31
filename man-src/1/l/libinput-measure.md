---

title: "libinput-measure(1)"
name: "libinput-measure"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libinput-measure/"
description: "libinput-measure – measure properties of devices"
---

<p>libinput-measure – measure properties of devices</p> <h2>SYNOPSIS</h2>
<pre><code>libinput measure [--help] &lt;feature&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libinput measure</b> tool measures properties of one (or more) devices. Depending on what is to be measured, this tool may not create a libinput context.</p>
<p>This is a debugging tool only, its output may change at any time. Do not rely on the output.</p>
<p>This tool usually needs to be run as root to have access to the /dev/input/eventX nodes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print help</dd>
</dl> <h2>FEATURES</h2>
<p>Features that can be measured include</p>
<dl> 
<dt><b><a href="/docs/linux/man/1-libinput-measure-fuzz/">libinput-measure-fuzz</a>(1)</b></dt> 
<dd>Measure touch fuzz to avoid pointer jitter</dd> 
<dt><b><a href="/docs/linux/man/1-libinput-measure-touch-size/">libinput-measure-touch-size</a>(1)</b></dt> 
<dd>Measure touch size and orientation</dd> 
<dt><b>libinput-measure-touchpad-size(1)</b></dt> 
<dd>Measure the size of a touchpad</dd> 
<dt><b><a href="/docs/linux/man/1-libinput-measure-touchpad-tap/">libinput-measure-touchpad-tap</a>(1)</b></dt> 
<dd>Measure tap-to-click time</dd> 
<dt><b><a href="/docs/linux/man/1-libinput-measure-touchpad-pressure/">libinput-measure-touchpad-pressure</a>(1)</b></dt> 
<dd>Measure touch pressure</dd>
</dl> <h2>LIBINPUT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-libinput/">libinput</a>(1)</b> suite</p>
