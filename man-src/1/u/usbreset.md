---
title: "usbreset(1)"
name: "usbreset"
section: "1"
letter: "u"
url: "/docs/linux/man/1-usbreset/"
description: "usbreset – send a USB port reset to a USB device"
---

<p>usbreset – send a USB port reset to a USB device</p> <h2>SYNOPSIS</h2>
<pre><code>usbreset [ device ]</code></pre><h2>DESCRIPTION</h2>
<p><b>usbreset</b> is a utility that performs resets on USB devices. It is particularly useful for situations where a USB device is unresponsive or exhibits erratic behavior. The USB <i>device</i> to be reset can be specified in one of three formats:</p>
<dl> 
<dt><b>VVVV:PPPP</b></dt> 
<dd>Reset by vendor and product IDs</dd> 
<dt><b>BBB/DDD</b></dt> 
<dd>Reset by bus and device number</dd> 
<dt><b>SN:SERIAL</b></dt> 
<dd>Reset by serial number</dd> 
<dt><b>Product</b></dt> 
<dd>Reset by product name</dd>
</dl>
<p>When run without any arguments, <b>usbreset</b> provides usage information and a list of connected USB devices, including their vendor and product IDs, bus and device numbers, and product names.</p>
 <h2>RETURN VALUE</h2>
<p>If the specified device is not found, a non-zero exit code is returned.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>Reset device with vendor ID 1234 and product ID 5678:</dt> 
<dd><b>usbreset 1234:5678</b>  </dd> 
<dt>Reset device 002 on bus 001:</dt> 
<dd><b>usbreset 001/002</b>  </dd> 
<dt>Reset device with serial number ABCDEF0</dt> 
<dd><b>usbreset SN:ABCDEF0</b>  </dd> 
<dt>Reset device named USB2.0 Hub:</dt> 
<dd><b>usbreset &quot;USB2.0 Hub&quot;</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Alan Stern &lt;stern@rowland.harvard.edu&gt;</p>
