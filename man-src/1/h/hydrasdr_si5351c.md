---
title: "hydrasdr_si5351c(1)"
name: "hydrasdr_si5351c"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hydrasdr_si5351c/"
description: "hydrasdr_si5351c – Configure, read, and write si5351c control registers."
---

<p>hydrasdr_si5351c – Configure, read, and write si5351c control registers.</p> <h2>DESCRIPTION</h2>
<p>Configure, read, and write si5351c control registers.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--config</b>: print textual configuration information</p>
<p><b>-n</b>, <b>--register</b> &lt;n&gt;: set register number for subsequent read/write operations</p>
<p><b>-r</b>, <b>--read</b>: read register specified by last <b>-n</b> argument, or all registers</p>
<p><b>-w</b>, <b>--write</b> &lt;v&gt;: write register specified by last <b>-n</b> argument with value &lt;v&gt;</p>
<p>[-s serial_number_64bits]: Open board with specified 64bits serial number.</p> <h2>EXAMPLES</h2>
<p>hydrasdr_si5351c -n 12 -r # reads from register 12</p>
<dl> 
<dt>hydrasdr_si5351c -r</dt> 
<dd># reads all registers</dd>
<dd>hydrasdr_si5351c -n 10 -w 22 # writes register 10 with 22 decimal</dd></dl> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
