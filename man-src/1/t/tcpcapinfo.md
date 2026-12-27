---
title: "tcpcapinfo(1)"
name: "tcpcapinfo"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpcapinfo/"
description: "tcpcapinfo – Pcap file dissector for debugging broken pcap files"
---

<p><b>tcpcapinfo</b> - Pcap file dissector for debugging broken pcap files</p> <h2>SYNOPSIS</h2>
<p>tcpcapinfo [-flags] [-flag [value]] [--option-name[[=| ]value]] &lt;pcap_file(s)&gt;</p><p>tcpcapinfo is a tool for decoding the structure of a pcap(3) file with a focus on finding broken pcap files and determining how two related pcap files might differ.</p><h2>DESCRIPTION</h2>
<p>tcpcapinfo will first print out the pcap_file_header_t in human readable form followed by a per-packet summary including the pcap_pkthdr_t and simple checksum value of the packet.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>number</i>, <b>--dbug</b>=<i>number</i></dt> 
<dd>Enable debugging output. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 5</pre> The default <i>number</i> for this option is: <br/> 0 <p>If configured with --enable-debug, then you can specify a verbosity level for debugging output. Higher numbers increase verbosity.</p> </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.  </dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd> 
<dt>70 (EX_SOFTWARE)</dt> 
<dd>libopts had an internal operational error. Please report it to autogen-users@lists.sourceforge.net. Thank you.</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright 2000-2012 Aaron Turner Copyright 2013 Fred Klassen - AppNeta For support please use the tcpreplay-users@lists.sourceforge.net mailing list. The latest version of this software is always available from: http://tcpreplay.appneta.com/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2012 Aaron Turner and Fred Klassen all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later.</p> <h2>BUGS</h2>
<p>Please send bug reports to: tcpreplay-users@lists.sourceforge.net</p> <h2>NOTES</h2>
<p>This manual page was <i>AutoGen</i>-erated from the <b>tcpcapinfo</b> option definitions.</p>
