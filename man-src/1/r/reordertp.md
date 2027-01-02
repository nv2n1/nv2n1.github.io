---
title: "reordertp(1)"
name: "reordertp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reordertp/"
description: "reordertp – Reorders incoming packets and reconstitutes the original RTP stream."
---

<p>reordertp – Reorders incoming packets and reconstitutes the original RTP stream.</p> <h2>SYNOPSIS</h2>
<pre><code>reordertp [-i &lt;RT priority&gt;] [-t &lt;ttl&gt;] [-b &lt;buffer length&gt;] [-U] [-m &lt;mtu&gt;] &lt;src host 1&gt; ... [&lt;src host N&gt;] &lt;dest host&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Reordertp is the companion software of aggregartp. It rorders incoming packets and reconstitutes the original RTP stream.</p> <h2>ITEMS</h2>
<p>Host format <b>[&lt;connect addr&gt;[:&lt;connect port&gt;]][@[&lt;bind addr][:&lt;bind port&gt;]]</b></p> <h2>OPTIONS</h2>
<p><b>-b</b> &lt;buffer length&gt; buffer length in ms</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options</dd> 
<dt><b>-i</b> &lt;RT priority&gt;</dt> 
<dd>Real time priority</dd> 
<dt><b>-m</b> &lt;mtu&gt;</dt> 
<dd>Specify the MTU</dd> 
<dt><b>-t</b> &lt;ttl&gt;</dt> 
<dd>TTL of the packets send by aggregartp</dd> 
<dt><b>-U</b></dt> 
<dd>Strip RTP header</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>aggregartp</b>(1). <b>ingests</b>(1). <b>multicat</b>(1), <b>offsets</b>(1). <br/> Read the README file for more information about the configuration of reordertp.</p> <h2>AUTHOR</h2>
<p>reordertp was written by Christophe Massiot.</p> <h2>LICENCE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This manual page was written by Rémi Duraffort &lt;ivoire at videolan dot org&gt;, for the Debian project (and may be used by others).</p>
