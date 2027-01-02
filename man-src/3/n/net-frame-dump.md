---
title: "Net::Frame::Dump(3)"
name: "net-frame-dump"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-frame-dump/"
description: "Net::Frame::Dump – base-class for a tcpdump like implementation"
---

<p>Net::Frame::Dump – base-class for a tcpdump like implementation</p> <h2>DESCRIPTION</h2>
<p><b>Net::Frame::Dump</b> is the base class for all dump modules. With them, you can open a device for live capture, for offline analysis, or for creating a pcap file.</p>
<p>See <b>Net::Frame::Dump::Offline</b>, <b>Net::Frame::Dump::Online</b>, <b>Net::Frame::Dump::Writer</b> for specific usage.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b> (%h)</dt> 
<dd>Base-class object constructor.</dd>
</dl> <h2>CONSTANTS</h2>
<p>Load them: use Net::Frame::Dump qw(:consts);</p>
<dl> 
<dt><b>NF_DUMP_LAYER_NULL</b></dt> 
 
<dt><b>NF_DUMP_LAYER_ETH</b></dt> 
 
<dt><b>NF_DUMP_LAYER_RAW</b></dt> 
 
<dt><b>NF_DUMP_LAYER_SLL</b></dt> 
 
<dt><b>NF_DUMP_LAYER_PPP</b></dt> 
 
<dt><b>NF_DUMP_LAYER_80211_RADIOTAP</b></dt> 
 
<dt><b>NF_DUMP_LAYER_80211</b></dt> 
<dd>Various supported link layers.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Frame::Dump::Online, Net::Frame::Dump::Offline, Net::Frame::Dump::Writer</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2020, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
