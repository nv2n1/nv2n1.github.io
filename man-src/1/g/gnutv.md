---
title: "gnutv(1)"
name: "gnutv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnutv/"
description: "gnutv – a digital tv utility."
---

<p>gnutv – a digital tv utility.</p> <h2>SYNOPSIS</h2>
<pre><code>gnutv [options]&lt;channelname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gnutv</b> commands.</p>
<p><b>gnutv</b> is a digital tv utility.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-adapter &lt;id&gt;</b></dt> 
<dd>adapter to use (default 0)</dd> 
<dt><b>-frontend &lt;id&gt;</b></dt> 
<dd>frontend to use (default 0)</dd> 
<dt><b>-demux &lt;id&gt;</b></dt> 
<dd>demux to use (default 0)</dd> 
<dt><b>-caslotnum &lt;id&gt;</b></dt> 
<dd>ca slot number to use (default 0)</dd> 
<dt><b>-channels &lt;filename&gt;</b></dt> 
<dd>channels.conf file</dd> 
<dt><b>-secfile &lt;filename&gt;</b></dt> 
<dd>Optional sec.conf file</dd> 
<dt><b>-secid &lt;secid&gt;</b></dt> 
<dd>ID of the SEC configuration to use, one of: 	* UNIVERSAL (default) - Europe, 10800 to 11800 MHz and 11600 to 12700 Mhz,	 Dual LO, loband 9750, hiband 10600 MHz 	* DBS - Expressvu, North America, 12200 to 12700 MHz, Single LO, 11250 MHz 	* STANDARD - 10945 to 11450 Mhz, Single LO, 10000 Mhz 	* ENHANCED - Astra, 10700 to 11700 MHz, Single LO, 9750 MHz 	* C-BAND - Big Dish, 3700 to 4200 MHz, Single LO, 5150 Mhz 	* C-MULTI - Big Dish - Multipoint LNBf, 3700 to 4200 MHz, Dual LO, H:5150MHz, V:5750MHz 	* One of the sec definitions from the secfile if supplied</dd> 
<dt><b>-out decoder</b></dt> 
<dd>Output to hardware decoder (default)</dd> 
<dt><b>-out decoderabypass</b></dt> 
<dd>Output to hardware decoder using audio bypass <b>-out dvr</b> Output stream to dvr device <b>-out null</b> Do not output anything <b>-out stdout</b> Output to stdout <b>-out file &lt;filename&gt;</b> Output stream to file <b>-out udp &lt;address&gt; &lt;port&gt;</b> Output stream to address:port using udp <b>-out udpif &lt;address&gt; &lt;port&gt; &lt;interface&gt;</b> Output stream to address:port using udp forcing the specified interface <b>-out rtp &lt;address&gt; &lt;port&gt;</b> Output stream to address:port using udp-rtp <b>-out rtpif &lt;address&gt; &lt;port&gt; &lt;interface&gt;</b> Output stream to address:port using udp-rtp forcing the specified interface</dd> 
<dt><b>-timeout &lt;secs&gt;</b></dt> 
<dd>Number of seconds to output channel for (0=&gt;exit immediately after successful tuning, default is to output forever)</dd> 
<dt><b>-cammenu</b></dt> 
<dd>Show the CAM menu</dd> 
<dt><b>-nomoveca</b></dt> 
<dd>Do not attempt to move CA descriptors from stream to programme level <b>-h</b> print this help text</dd>
</dl>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
