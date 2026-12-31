---
title: "pppstats(8)"
name: "pppstats"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppstats/"
description: "pppstats – print PPP statistics"
---

<p>pppstats – print PPP statistics</p> <h2>SYNOPSIS</h2>
<pre><code>pppstats [ -a ] [ -d ] [ -v ] [ -r ] [ -z ] [ -c &lt;count&gt; ] [ -w &lt;secs&gt; ] [ interface ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pppstats</b> utility reports PPP-related statistics at regular intervals for the specified PPP interface. If the interface is unspecified, it will default to ppp0. The display is split horizontally into input and output sections containing columns of statistics describing the properties and volume of packets received and transmitted by the interface.</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Display absolute values rather than deltas. With this option, all reports show statistics for the time since the link was initiated. Without this option, the second and subsequent reports show statistics for the time since the last report.</dd> 
<dt><b>-d</b></dt> 
<dd>Show data rate (kB/s) instead of bytes.</dd> 
<dt><b>-c <i>count</i></b></dt> 
<dd>Repeat the display <i>count</i> times. If this option is not specified, the default repeat count is 1 if the <b>-w</b> option is not specified, otherwise infinity.</dd> 
<dt><b>-r</b></dt> 
<dd>Display additional statistics summarizing the compression ratio achieved by the packet compression algorithm in use.</dd> 
<dt><b>-v</b></dt> 
<dd>Display additional statistics relating to the performance of the Van Jacobson TCP header compression algorithm.</dd> 
<dt><b>-w <i>wait</i></b></dt> 
<dd>Pause <i>wait</i> seconds between each display. If this option is not specified, the default interval is 5 seconds.</dd> 
<dt><b>-z</b></dt> 
<dd>Instead of the standard display, show statistics indicating the performance of the packet compression algorithm in use.</dd>
</dl>
<p>The following fields are printed on the input side when the <b>-z</b> option is not used:</p>
<dl> 
<dt><b>IN</b></dt> 
<dd>The total number of bytes received by this interface.</dd> 
<dt><b>PACK</b></dt> 
<dd>The total number of packets received by this interface.</dd> 
<dt><b>VJCOMP</b></dt> 
<dd>The number of header-compressed TCP packets received by this interface.</dd> 
<dt><b>VJUNC</b></dt> 
<dd>The number of header-uncompressed TCP packets received by this interface. Not reported when the <b>-r</b> option is specified.</dd> 
<dt><b>VJERR</b></dt> 
<dd>The number of corrupted or bogus header-compressed TCP packets received by this interface. Not reported when the <b>-r</b> option is specified.</dd> 
<dt><b>VJTOSS</b></dt> 
<dd>The number of VJ header-compressed TCP packets dropped on reception by this interface because of preceding errors. Only reported when the <b>-v</b> option is specified.</dd> 
<dt><b>NON-VJ</b></dt> 
<dd>The total number of non-TCP packets received by this interface. Only reported when the <b>-v</b> option is specified.</dd> 
<dt><b>RATIO</b></dt> 
<dd>The compression ratio achieved for received packets by the packet compression scheme in use, defined as the uncompressed size divided by the compressed size. Only reported when the <b>-r</b> option is specified.</dd> 
<dt><b>UBYTE</b></dt> 
<dd>The total number of bytes received, after decompression of compressed packets. Only reported when the <b>-r</b> option is specified.</dd>
</dl>
<p>The following fields are printed on the output side:</p>
<dl> 
<dt><b>OUT</b></dt> 
<dd>The total number of bytes transmitted from this interface.</dd> 
<dt><b>PACK</b></dt> 
<dd>The total number of packets transmitted from this interface.</dd> 
<dt><b>VJCOMP</b></dt> 
<dd>The number of TCP packets transmitted from this interface with VJ-compressed TCP headers.</dd> 
<dt><b>VJUNC</b></dt> 
<dd>The number of TCP packets transmitted from this interface with VJ-uncompressed TCP headers. Not reported when the <b>-r</b> option is specified.</dd> 
<dt><b>NON-VJ</b></dt> 
<dd>The total number of non-TCP packets transmitted from this interface. Not reported when the <b>-r</b> option is specified.</dd> 
<dt><b>VJSRCH</b></dt> 
<dd>The number of searches for the cached header entry for a VJ header compressed TCP packet. Only reported when the <b>-v</b> option is specified.</dd> 
<dt><b>VJMISS</b></dt> 
<dd>The number of failed searches for the cached header entry for a VJ header compressed TCP packet. Only reported when the <b>-v</b> option is specified.</dd> 
<dt><b>RATIO</b></dt> 
<dd>The compression ratio achieved for transmitted packets by the packet compression scheme in use, defined as the size before compression divided by the compressed size. Only reported when the <b>-r</b> option is specified.</dd> 
<dt><b>UBYTE</b></dt> 
<dd>The total number of bytes to be transmitted, before packet compression is applied. Only reported when the <b>-r</b> option is specified.</dd>
</dl>
<p>When the <b>-z</b> option is specified, <b>pppstats</b> instead displays the following fields, relating to the packet compression algorithm currently in use. If packet compression is not in use, these fields will all display zeroes. The fields displayed on the input side are:</p>
<dl> 
<dt><b>COMPRESSED BYTE</b></dt> 
<dd>The number of bytes of compressed packets received.</dd> 
<dt><b>COMPRESSED PACK</b></dt> 
<dd>The number of compressed packets received.</dd> 
<dt><b>INCOMPRESSIBLE BYTE</b></dt> 
<dd>The number of bytes of incompressible packets (that is, those which were transmitted in uncompressed form) received.</dd> 
<dt><b>INCOMPRESSIBLE PACK</b></dt> 
<dd>The number of incompressible packets received.</dd> 
<dt><b>COMP RATIO</b></dt> 
<dd>The recent compression ratio for incoming packets, defined as the uncompressed size divided by the compressed size (including both compressible and incompressible packets).</dd>
</dl>
<p>The fields displayed on the output side are:</p>
<dl> 
<dt><b>COMPRESSED BYTE</b></dt> 
<dd>The number of bytes of compressed packets transmitted.</dd> 
<dt><b>COMPRESSED PACK</b></dt> 
<dd>The number of compressed packets transmitted.</dd> 
<dt><b>INCOMPRESSIBLE BYTE</b></dt> 
<dd>The number of bytes of incompressible packets transmitted (that is, those which were transmitted in uncompressed form).</dd> 
<dt><b>INCOMPRESSIBLE PACK</b></dt> 
<dd>The number of incompressible packets transmitted.</dd> 
<dt><b>COMP RATIO</b></dt> 
<dd>The recent compression ratio for outgoing packets.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pppd/">pppd</a>(8)</p>
