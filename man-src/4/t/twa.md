---
title: "twa(4)"
name: "twa"
section: "4"
letter: "t"
url: "/docs/linux/man/4-twa/"
description: "twa – 3ware 9000/9500/9550/9650 series SATA RAID controllers driver"
---

<p><code>twa</code> – 3ware 9000/9500/9550/9650 series SATA RAID controllers driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device scbus device twa</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>twa_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>twa</code> driver provides support for AMCC's 3ware 9000/9500/9550/9650 series SATA controllers.</p>
<p>These controllers are available in 4, 8, 12 or 16-port configurations, and support the following RAID levels: 0, 1, 10, 5, 50. The device nodes for the controllers are of the form /dev/twa<var>X</var>, where <var>X</var> is the controller number. The driver is implemented as a SCSI SIM under CAM, and, as such, the logical units that it controls are accessible via the device nodes, /dev/da<var>Y</var>, where <var>Y</var> is the logical unit number.</p> <h2>HARDWARE</h2>
<p>The <code>twa</code> driver supports the following SATA RAID controllers:</p>

<ul> <li>AMCC's 3ware 9500S-4LP</li> <li>AMCC's 3ware 9500S-8</li> <li>AMCC's 3ware 9500S-8MI</li> <li>AMCC's 3ware 9500S-12</li> <li>AMCC's 3ware 9500S-12MI</li> <li>AMCC's 3ware 9500SX-4LP</li> <li>AMCC's 3ware 9500SX-8LP</li> <li>AMCC's 3ware 9500SX-12</li> <li>AMCC's 3ware 9500SX-12MI</li> <li>AMCC's 3ware 9500SX-16ML</li> <li>AMCC's 3ware 9550SX-4LP</li> <li>AMCC's 3ware 9550SX-8LP</li> <li>AMCC's 3ware 9550SX-12</li> <li>AMCC's 3ware 9550SX-12MI</li> <li>AMCC's 3ware 9550SX-16ML</li> <li>AMCC's 3ware 9650SE-2LP</li> <li>AMCC's 3ware 9650SE-4LPML</li> <li>AMCC's 3ware 9650SE-8LPML</li> <li>AMCC's 3ware 9650SE-12ML</li> <li>AMCC's 3ware 9650SE-16ML</li> <li>AMCC's 3ware 9650SE-24M8</li>
</ul> <h2>DIAGNOSTICS</h2>
<p>Whenever the driver encounters a command failure, it prints out an error code in the format: &quot;<code>ERROR: (&lt;error source&gt;: &lt;error code&gt;):</code>&quot;, followed by a text description of the error. There are other error messages and warnings that the driver prints out, depending on the kinds of errors that it encounters. If the driver is compiled with <code>TWA_DEBUG</code> defined, it prints out a whole bunch of debug messages, the quantity of which varies depending on the value assigned to <code>TWA_DEBUG</code> (0 to 10).</p> <h2>AUTHORS</h2>
<p>The <code>twa</code> driver and manpage were written by Vinod Kashyap &lt;<a href="mailto:vkashyap@FreeBSD.org">vkashyap@FreeBSD.org</a>&gt;.</p>
