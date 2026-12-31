---
title: "gnokiid(8)"
name: "gnokiid"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnokiid/"
description: "gnokiid – create a virtual modem for old Nokia mobile phones"
---

<p>gnokiid – create a virtual modem for old Nokia mobile phones</p> <h2>SYNOPSIS</h2>
<p>gnokiid</p><p>gnokiid [--help|--version|--debug]</p><h2>DESCRIPTION</h2>
<p><b>gnokiid</b></p>
<p>is a tool from the gnokii tool suite used to create a virtual modem device with a Nokia portable telephone. The virtual modem device is usually accessed via a symbolic link called /dev/gnokii (created automatically by <b><a href="/docs/linux/man/8-mgnokiidev/">mgnokiidev</a></b>(8)). Please note that you don't need a virtual modem when you have real modem accepting AT Hayes commands (most of the modern phones). gnokiid was written for the phones that supported data transfer but didn't expose AT layer (namely Nokia 6110, 6130, 6150, 5110, 5130).</p>

<p>After <b>gnokiid</b> has created the virtual modem, it can be accessed like any other Hayes-compatible modem by such programs as the terminal program <b><a href="/docs/linux/man/1-minicom/">minicom</a></b>(1) or the PPP daemon <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8) to make standard data connections to remote computers.</p>

<p>The full range of portable telephone functions (SMS messaging, phone book, operator logos, etc.) are accessed using the command-line program <b><a href="/docs/linux/man/1-gnokii/">gnokii</a></b>(1) or the graphical interface program <b>xgnokii</b>(1x).</p>

<p>gnokii is a Linux/Unix tool suite and (eventually) modem/fax driver for Nokia mobile phones, released under the GPL.</p>
<p>gnokii supports most phones from the 3810/8110 and 5110/6110 series, details including bugs specific to each series appear in the files Docs/README-3810 and Docs/README-6110 respectively.</p>
 <h2>OPTIONS</h2>
<p>If called without any options, <b>gnokiid</b> will set up a virtual modem device using the settings in <a href="/docs/linux/man/1-gnokii/">gnokii</a>(1) config file (if it exists). Otherwise,</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>print out a short usage message</dd> 
<dt><b>--version</b></dt> 
<dd>print out version, copyright, phone, and serial device info</dd> 
<dt><b>--debug</b></dt> 
<dd>uses STDIN/STDOUT for a virtual modem</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Various error messages are printed to STDERR.</p> <h2>BUGS</h2>
<p>Hmmm...</p>

 <h2>AUTHOR</h2>
<p>Hugh Blemings &lt;hugh at blemings dot org&gt; and Pavel Janik ml. &lt;Pavel.Janik at suse dot cz&gt; are the authors of the gnokii tool suite.</p>
<p>This manual page was written by Erik Rossen &lt;rossen at freesurf dot ch&gt;.</p>
<p>See also Docs/CREDITS from the gnokii sources.</p> <h2>COPYING</h2>
<p>This program is distributed under the GNU Public License Version 2, or (at your option) any later version..</p>
 <h2>SEE ALSO</h2>
<p>gnokii, xgnokii, mgnokiidev</p>
