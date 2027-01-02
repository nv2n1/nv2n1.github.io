---
title: "hydrasdr_clockgen(7)"
name: "hydrasdr_clockgen"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hydrasdr_clockgen/"
description: "hydrasdr_clockgen – HydraSDR Clock Generator Tool."
---

<p>hydrasdr_clockgen – HydraSDR Clock Generator Tool.</p> <h2>DESCRIPTION</h2>
<p>Query, Read, and Write device clock registers.</p> <h2>USAGE</h2>
<p>hydrasdr_clockgen [options]</p> <h2>OPTIONS</h2>
<p>-c, --config: print textual configuration information</p>
<p>-n, --register &lt;n&gt;: set register number [0-255] for subsequent read/write operations</p>
<p>-r, --read: read register specified by last -n argument, or all registers</p>
<p>-w, --write &lt;v&gt;: write register specified by last -n argument with value &lt;v&gt;</p>
<p>-s serial_number_64bits: Open board with specified 64bits serial number.</p>
<p>-h Show help</p> <h2>EXAMPLES</h2>
<p>&lt;command&gt; -n 12 -r # reads from register 12</p>
<p>&lt;command&gt; -r # reads all registers</p>
<p>&lt;command&gt; -n 10 -w 22 # writes register 10 with 22 decimal</p> <h2>AUTHORS</h2><p> <b>HydraSDR RFOne</b> <br/> was primarily written by Benjamin VERNOUX.</p> <h2>SEE ALSO</h2>
<p>Package documentation in /usr/share/doc/hydrasdr-tools/</p>
<p>For more information visit https://www.hydrasdr.com</p>
