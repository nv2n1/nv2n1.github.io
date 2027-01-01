---
title: "vpd(4)"
name: "vpd"
section: "4"
letter: "v"
url: "/docs/linux/man/4-vpd/"
description: "vpd – Vital Product Data kernel interface"
---

<p><code>vpd</code> – Vital Product Data kernel interface</p> <h2>SYNOPSIS</h2>
<pre><code>device vpd</code></pre><h2>DESCRIPTION</h2>
<p>IBM ThinkPad notebooks (and most IBM desktop PCs) have a 48-byte Vital Product Data (VPD) structure located in the BIOS Shadow RAM.</p>
<p>The VPD provides machine type and model information, the build ID (this is roughly the BIOS version) and serial number information.</p>
<p>The <code>vpd</code> driver scans the BIOS area and claims the memory used by the VPD structure. It provides the sysctl(3) branch <var>hw.vpd</var> to allow this information to be accessed by the userland. The following variables are provided, one per VPD attachment (there should only be one):</p>

<dl> 
<dt><code>MACHINE_TYPE</code></dt> 
<dd>(<var>machine.type</var>) Machine type.</dd> 
<dt><code>MACHINE_MODEL</code></dt> 
<dd>(<var>machine.model</var>) Machine model.</dd> 
<dt><code>BUILD_ID</code></dt> 
<dd>(<var>build.id</var>) BIOS Build ID.</dd> 
<dt><code>SERIAL_BOX</code></dt> 
<dd>(<var>serial.box</var>) Box Serial Number.</dd> 
<dt><code>SERIAL_PLANAR</code></dt> 
<dd>(<var>serial.planar</var>) Motherboard Serial Number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><cite>TP General - Using the BIOS Build ID to identify IBM ThinkPad systems, Reference #: MIGR-45120, <a href="http://www.ibm.com/support/docview.wss?uid=psg1MIGR-45120">http://www.ibm.com/support/docview.wss?uid=psg1MIGR-45120</a>, November 22, 2002.</cite></p> <h2>HISTORY</h2>
<p>The <code>vpd</code> driver first appeared in FreeBSD 5.1.</p> <h2>AUTHORS</h2>
<p>The <code>vpd</code> driver and this manual page were written by Matthew N. Dodd &lt;<a href="mailto:mdodd@FreeBSD.org">mdodd@FreeBSD.org</a>&gt;.</p>
