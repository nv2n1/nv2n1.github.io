---

title: "b43-fwcutter(1)"
name: "b43-fwcutter"
section: "1"
letter: "b"
url: "/docs/linux/man/1-b43-fwcutter/"
description: "b43-fwcutter – Utility for extracting Broadcom 43xx firmware"
---

<p>b43-fwcutter – Utility for extracting Broadcom 43xx firmware</p> <h2>SYNOPSIS</h2>
<pre><code>b43-fwcutter [OPTION] [DRIVER]</code></pre><h2>DESCRIPTION</h2>
<p>b43-fwcutter can extract the firmware for your Broadcom 43xx hardware from different closed source drivers. The b43 driver depends on these firmware files and can't work without them.</p>
<p>Currently b43-fwcutter supports Apple MacOS X, Microsoft Windows and Linux drivers, but keep in mind that b43-fwcutter doesn't support all driver versions.</p>
<p>Example:</p>
<dl> 
 
<dd>b43-fwcutter bcmwl5.sys</dd>
</dl>
<p>to cut the firmware out of bcmwl5.sys</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>|--list</dt> 
<dd>List supported driver versions</dd> 
<dt><b>-i</b>|--identify</dt> 
<dd>Only identify the driver file (don't extract)</dd> 
<dt><b>-w</b>|--target-dir DIR</dt> 
<dd>Extract and write firmware to DIR</dd> 
<dt><b>-a</b>|--alt-iv</dt> 
<dd>Extract alternative initvals (only 3.10.x.x)</dd> 
<dt><b>-v</b>|--version</dt> 
<dd>Print b43-fwcutter version</dd> 
<dt><b>-h</b>|--help</dt> 
<dd>Print help information</dd>
</dl> <h2>AUTHORS</h2>
<p>b43 development team, http://wireless.kernel.org/en/users/Drivers/b43</p>
