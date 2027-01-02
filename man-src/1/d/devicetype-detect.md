---
title: "devicetype-detect(1)"
name: "devicetype-detect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-devicetype-detect/"
description: "devicetype-detect – attempt to detect the type of the current device"
---

<p>devicetype-detect – attempt to detect the type of the current device</p> <h2>SYNOPSIS</h2>
<pre><code>devicetype-detect [-h|--help|-v|--verbose|-V| --version|--compat]</code></pre><h2>DESCRIPTION</h2>
<p><b>devicetype-detect</b> attempts to determine device class of the running system based on the display size, display resolution, and presence or absence of a battery. Depending on the detected device, one of &quot;phone&quot;, &quot;desktop&quot;, &quot;netbook&quot;, or &quot;laptop&quot; will be printed to STDOUT.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display a usage message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print extra information to STDERR during detection</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>--compat</b></dt> 
<dd>Attempt to mimic the return codes for <b><a href="/docs/linux/man/1-laptop-detect/">laptop-detect</a></b>(1)</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Detection was successfully attempted</dd> 
<dt><b>1</b></dt> 
<dd>Detection was successfully attempted, and device is a desktop (has no battery) [only in <b>--compat</b> mode]</dd> 
<dt><b>2</b></dt> 
<dd>Invalid Options</dd> 
<dt><b>Others</b></dt> 
<dd>Errors in the detection process (please report a bug)</dd>
</dl> <h2>NOTES</h2>
<p>The device type detection is necessarily crude, and would benefit hugely from clearer product differentiation. With &quot;phones&quot; having resolutions of 1280x720 or greater, &quot;laptops&quot; available down to 3.7&quot; diagonal, &quot;desktops&quot; with internal batteries for &quot;power conditioning&quot;, and an increasing presence of modems, both AT and 3G in devices of all classes, device class is often determined by the usage model of specific individuals, rather than objective measurements of the device.</p> <h2>BUGS</h2>
<p>It would be a great boon to be able to detect tablets by determining if there is a physical keyboard available.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-laptop-detect/">laptop-detect</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Written by Emmet Hikory</p>
