---
title: "dvbscan(1)"
name: "dvbscan"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvbscan/"
description: "dvbscan – a program to produce DVB-T channels.conf files."
---

<p>dvbscan – a program to produce DVB-T channels.conf files.</p> <h2>SYNOPSIS</h2>
<pre><code>dvbscan [options]&lt;initialscanfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dvbscan</b> commands.</p>
<p><b>dvbscan</b> is a program to produce DVB-T channels.conf files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b> -h</b></dt> 
<dd>print this help text</dd> 
<dt><b>-adapter &lt;id&gt;</b></dt> 
<dd>adapter to use (default 0)</dd> 
<dt><b>-frontend &lt;id&gt;</b></dt> 
<dd>frontend to use (default 0)</dd> 
<dt><b>-demux &lt;id&gt;</b></dt> 
<dd>demux to use (default 0)</dd> 
<dt><b>-secfile &lt;filename&gt;</b></dt> 
<dd>Optional sec.conf file</dd> 
<dt><b>-secid &lt;secid&gt;</b></dt> 
<dd>ID of the SEC configuration to use, one of: 	* UNIVERSAL (default) - Europe, 10800 to 11800 MHz and 11600 to 12700 Mhz,	 Dual LO, loband 9750, hiband 10600 MHz 	* DBS - Expressvu, North America, 12200 to 12700 MHz, Single LO, 11250 MHz 	* STANDARD - 10945 to 11450 Mhz, Single LO, 10000 Mhz 	* ENHANCED - Astra, 10700 to 11700 MHz, Single LO, 9750 MHz 	* C-BAND - Big Dish, 3700 to 4200 MHz, Single LO, 5150 Mhz 	* C-MULTI - Big Dish - Multipoint LNBf, 3700 to 4200 MHz, Dual LO, H:5150MHz, V:5750MHz 	* One of the sec definitions from the secfile if supplied</dd> 
<dt><b>-satpos &lt;position&gt;</b></dt> 
<dd>Specify DISEQC switch position for DVB-S</dd> 
<dt><b>-inversion &lt;on|off|auto&gt;</b></dt> 
<dd>Specify inversion (default: auto)</dd> 
<dt><b>-uk-ordering</b></dt> 
<dd>Use UK DVB-T channel ordering if present.</dd> 
<dt><b>-timeout &lt;secs&gt;</b></dt> 
<dd>Specify filter timeout to use (standard specced values will be used by default)</dd> 
<dt><b>-filter &lt;filter&gt;</b></dt> 
<dd>Specify service filter, a comma seperated list of the following tokens: If no filter is supplied, all services will be output 	* tv - Output TV channels 	* radio - Output radio channels 	* other - Output other channels * encrypted - Output encrypted channels</dd> 
<dt><b>-out raw &lt;filename&gt;|-</b></dt> 
<dd>Output in raw format to &lt;filename&gt; or stdout <b>-out channels &lt;filename&gt;|-</b> Output in channels.conf format to &lt;filename&gt; or stdout <b>-out vdr12 &lt;filename&gt;|-</b> Output in vdr 1.2.x format to &lt;filename&gt; or stdout <b>-out vdr13 &lt;filename&gt;|-</b> Output in vdr 1.3.x format to &lt;filename&gt; or stdout</dd>
</dl>
<p>This manual page was written by Uwe Bugla &lt;uwe.bugla@gmx.de&gt;.</p>
