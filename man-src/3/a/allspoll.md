---
title: "AllSPoll(3)"
name: "allspoll"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allspoll/"
description: "AllSPoll – serial poll multiple devices"
---

<p>AllSPoll – serial poll multiple devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void AllSPoll(int board_desc, Addr4882_t *addressList, short *resultList);
void AllSpoll(int board_desc, const Addr4882_t *addressList, short *resultList);</code></pre><h2>DESCRIPTION</h2>
<p>AllSPoll() causes the interface board specified by <i>board_desc</i> to serial poll all the GPIB addresses specified in the <i>addressList</i> array. The results of the serial polls are stored into <i>resultList</i>. If you only wish to serial poll a single device, ReadStatusByte() or ibrsp() may be more convenient.</p>
<p>This function may also be invoked with the alternate capitalization 'AllSpoll' for compatibility with NI's library.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
