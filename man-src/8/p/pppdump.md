---
title: "pppdump(8)"
name: "pppdump"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppdump/"
description: "pppdump – convert PPP record file to readable format"
---

<p>pppdump – convert PPP record file to readable format</p> <h2>SYNOPSIS</h2>
<pre><code>pppdump [ -h | -p [ -d ]] [ -r ] [ -a ] [ -m mru ] [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pppdump</b> utility converts the files written using the <i>record</i> option of <b>pppd</b> into a human-readable format. If one or more filenames are specified, <b>pppdump</b> will read each in turn; otherwise it will read its standard input. In each case the result is written to standard output.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Prints the bytes sent and received in hexadecimal. If neither this option nor the <b>-p</b> option is specified, the bytes are printed as the characters themselves, with non-printing and non-ASCII characters printed as escape sequences.</dd> 
<dt><b>-p</b></dt> 
<dd>Collects the bytes sent and received into PPP packets, interpreting the async HDLC framing and escape characters and checking the FCS (frame check sequence) of each packet. The packets are printed as hex values and as characters (non-printable characters are printed as `.').</dd> 
<dt><b>-d</b></dt> 
<dd>With the <b>-p</b> option, this option causes <b>pppdump</b> to decompress packets which have been compressed with the BSD-Compress or Deflate methods.</dd> 
<dt><b>-r</b></dt> 
<dd>Reverses the direction indicators, so that `sent' is printed for bytes or packets received, and `rcvd' is printed for bytes or packets sent.</dd> 
<dt><b>-a</b></dt> 
<dd>Prints absolute times.</dd> 
<dt><b>-m <i>mru</i></b></dt> 
<dd>Use <i>mru</i> as the MRU (maximum receive unit) for both directions of the link when checking for over-length PPP packets (with the <b>-p</b> option).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pppd/">pppd</a>(8)</p>
