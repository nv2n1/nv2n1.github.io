---
title: "aggregartp(1)"
name: "aggregartp"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aggregartp/"
description: "aggregartp – Splits a single RTP stream to several contribution links with load balancing."
---

<p>aggregartp – Splits a single RTP stream to several contribution links with load balancing.</p> <h2>SYNOPSIS</h2>
<pre><code>aggregartp [-i &lt;RT priority&gt;] [-t &lt;ttl&gt;] [-o] [-o &lt;SSRC IP&gt;] [-U] [-m &lt;mtu&gt;] @&lt;src host&gt; &lt;dest host 1&gt;[,&lt;weight 1&gt;] ... [&lt;dest host N&gt;,&lt;weight N&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Aggregartp split a single RTP stream to several contributions links with load balancing.</p> <h2>ITEMS</h2>
<p>Host format <b>[&lt;connect addr&gt;[:&lt;connect port&gt;]][@[&lt;bind addr][:&lt;bind port&gt;]]</b></p> <h2>OPTIONS</h2>
<p><b>-h</b> Show summary of options</p>
<dl> 
<dt><b>-i</b> &lt;RT priority&gt;</dt> 
<dd>Real time priority</dd> 
<dt><b>-m</b> &lt;mtu&gt;</dt> 
<dd>Specify the MTU</dd> 
<dt><b>-o</b> &lt;SSRC IP&gt;</dt> 
<dd>RTP SSRC</dd> 
<dt><b>-t</b> &lt;ttl&gt;</dt> 
<dd>TTL of the packets send by aggregartp</dd> 
<dt><b>-U</b></dt> 
<dd>Prepend RTP header</dd> 
<dt><b>-w</b></dt> 
<dd>Overwrite RTP timestamps</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>reordertp</b>(1). <b>ingests</b>(1). <b>multicat</b>(1), <b>offsets</b>(1). <br/> Read the README file for more information about the configuration of aggregartp.</p> <h2>AUTHOR</h2>
<p>aggregartp was written by Christophe Massiot.</p> <h2>LICENCE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This manual page was written by Rémi Duraffort &lt;ivoire at videolan dot org&gt;, for the Debian project (and may be used by others).</p>
