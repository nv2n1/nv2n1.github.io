---
title: "multicat(1)"
name: "multicat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-multicat/"
description: "multicat – Multicast equivalent of Netcat"
---

<p>multicat – Multicast equivalent of Netcat</p> <h2>SYNOPSIS</h2>
<pre><code>multicat [-i &lt;RT priority&gt;] [-t &lt;ttl&gt;] [-f] [-p &lt;PCR PID&gt;] [-s &lt;chunks&gt;] [-n &lt;chunks&gt;] [-k &lt;start time&gt;] [-d &lt;duration&gt;] [-a] [-r &lt;file duration&gt;] [-S &lt;SSRC IP&gt;] [-u] [-U] [-m &lt;payload size&gt;] &lt;input item&gt; &lt;output item&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Multicat is a 1 input/1 output application. Inputs and outputs can be network streams (unicast and multicast, IPv4 and IPv6), files, directories, character devices or FIFOs. It is thought to be a multicast equivalent of the popular netcat tool.</p>
<p>Multicat tries to rebuild the internal clock of the input stream; but it wants to remain agnostic of what is transported, so in case of files and directories, the said clock is stored to an auxiliary file (example.aux accompanies example.ts) while recording. Other inputs are considered &quot;live&quot;, and the input clock is simply derived from the reception time of the packets.</p> <h2>ITEMS</h2>
<p>Item format <b>&lt;file path | device path | FIFO path | network host&gt;</b></p>
<dl> 
<dt>Host format <b>[&lt;connect addr&gt;[:&lt;connect port&gt;]][@[&lt;bind addr][:&lt;bind port&gt;]][/&lt;options&gt;]</b></dt> 

</dl> <h2>OPTIONS</h2>
<p><b>-a</b> Append to existing destination file (risky)</p>
<dl> 
<dt><b>-d</b> &lt;duration&gt;</dt> 
<dd>Exit after a definite time (in 27 MHz units)</dd> 
<dt><b>-f</b></dt> 
<dd>Output packets as fast as possible</dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options</dd> 
<dt><b>-i</b> &lt;RT priority&gt;</dt> 
<dd>Real time priority</dd> 
<dt><b>-k</b> &lt;time&gt;</dt> 
<dd>Start at the given position (in 27 MHz units, negative = from the end)</dd> 
<dt><b>-m</b> &lt;payload size&gt;</dt> 
<dd>Size of the payload chunk, excluding optional RTP header (default 1316)</dd> 
<dt><b>-n</b> &lt;chunks&gt;</dt> 
<dd>Exit after playing N chunks of payload</dd> 
<dt><b>-p</b> &lt;PCR PID&gt;</dt> 
<dd>PCR PID</dd> 
<dt><b>-r</b> &lt;duration&gt;</dt> 
<dd>In directory mode, rotate file after this duration (default: 97200000000 ticks = 1 hour)</dd> 
<dt><b>-s</b> &lt;chunks&gt;</dt> 
<dd>Skip the first N chunks of payload</dd> 
<dt><b>-S</b> &lt;SSRC IP&gt;</dt> 
<dd>Overwrite or create RTP SSRC</dd> 
<dt><b>-t</b> &lt;ttl&gt;</dt> 
<dd>TTL of the packets send by multicat</dd> 
<dt><b>-u</b></dt> 
<dd>Source has no RTP header</dd> 
<dt><b>-U</b></dt> 
<dd>Destination has no RTP header</dd> 
<dt><b>-X</b></dt> 
<dd>Pass-thought all packets to stdout</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>aggregartp</b>(1), <b>reordertp</b>(1). <b>ingests</b>(1). <b>offsets</b>(1). <br/> Read the README file for more information about the configuration of multicat.</p> <h2>AUTHOR</h2>
<p>multicat was written by Christophe Massiot.</p> <h2>LICENCE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This manual page was written by Rémi Duraffort &lt;ivoire at videolan dot org&gt;, for the Debian project (and may be used by others).</p>
