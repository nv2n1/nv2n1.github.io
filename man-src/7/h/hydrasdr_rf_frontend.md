---
title: "hydrasdr_rf_frontend(7)"
name: "hydrasdr_rf_frontend"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hydrasdr_rf_frontend/"
description: "hydrasdr_rf_frontend – HydraSDR RF Frontend Tool."
---

<p>hydrasdr_rf_frontend – HydraSDR RF Frontend Tool.</p> <h2>DESCRIPTION</h2>
<p>Query, Read, and Write device registers.</p> <h2>OPTIONS</h2>
<p>-h Show help</p>
<p>-n, --register &lt;n&gt;: set register &lt;n&gt;[0,0] for subsequent read/write operations</p>
<p>-r, --read: read register specified by last -n argument, or all registers</p>
<p>-w, --write &lt;v&gt;: write register specified by last -n argument with value &lt;v&gt;[0,255]</p>
<p>-s serial_number_64bits: Open board with specified 64bits serial number.</p>
 <h2>EXAMPLES</h2>
<p>&lt;command&gt; -n 12 -r # reads from register 12</p>
<p>&lt;command&gt; -r # reads all registers</p>
<p>&lt;command&gt; -n 10 -w 22 # writes register 10 with 22 decimal</p> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
