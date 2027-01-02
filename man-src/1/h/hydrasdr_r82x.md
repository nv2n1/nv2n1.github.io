---
title: "hydrasdr_r82x(1)"
name: "hydrasdr_r82x"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydrasdr_r82x/"
description: "hydrasdr_r82x – display, configure, and write r82x hardware registers."
---

<p>hydrasdr_r82x – display, configure, and write r82x hardware registers.</p> <h2>DESCRIPTION</h2>
<p>Use the 32 r82x registers.</p> <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--register</b> &lt;n&gt;: set register &lt;n&gt;[0,31] for subsequent read/write operations</p>
<p><b>-r</b>, <b>--read</b>: read register specified by last <b>-n</b> argument, or all registers</p>
<p><b>-w</b>, <b>--write</b> &lt;v&gt;: write register specified by last <b>-n</b> argument with value &lt;v&gt;[0,255]</p>
<p><b>-c</b>, <b>--config</b>: configure registers to r82x default mode for test</p>
<p>-s [serial_number_64bits]: Open board with specified 64bits serial number.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>hydrasdr_r82x -n 12 -r</dt> 
<dd># reads from register 12</dd> 
<dt>hydrasdr_r82x -r</dt> 
<dd># reads all registers</dd> 
<dt>hydrasdr_r82x -n 10 -w 22</dt> 
<dd># writes register 10 with 22 decimal</dd>
</dl> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
