---
title: "FindLstn(3)"
name: "findlstn"
section: "3"
letter: "f"
url: "/docs/linux/man/3-findlstn/"
description: "FindLstn – find devices"
---

<p>FindLstn – find devices</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
void FindLstn(int board_desc, const Addr4882_t padList[], Addr4882_t resultList[], int maxNumResults);</code></pre><h2>DESCRIPTION</h2>
<p>FindLstn() will check the primary addresses in the <i>padList</i> array for devices. The GPIB addresses of all devices found will be stored in the <i>resultList</i> array, and ibcnt will be set to the number of devices found. The <i>maxNumResults</i> parameter limits the maximum number of results that will be returned, and is usually set to the number of elements in the <i>resultList</i> array. If more than <i>maxNumResults</i> devices are found, an ETAB error is returned in iberr. The <i>padList</i> should consist of primary addresses only, with no secondary addresses (all possible secondary addresses will be checked as necessary).</p>
<p>Your GPIB board must have the capability to monitor the NDAC bus line in order to use this function (see iblines).</p>
<p>This function has the additional effect of addressing the board as talker for the duration of the Find Listeners protocol, which is beyond what IEEE 488.2 specifies. This is done because some boards cannot reliably read the state of the NDAC bus line unless they are the talker. Being the talker causes the board's gpib transceiver to configure NDAC as an input, so its state can be reliably read from the bus through the transceiver.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
