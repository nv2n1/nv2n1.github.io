---
title: "ttylinkd.conf(5)"
name: "ttylinkd-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-ttylinkd-conf/"
description: "ttylinkd.conf – ttylinkd configuration file."
---

<p>ttylinkd.conf – ttylinkd configuration file.</p> <h2>DESCRIPTION</h2>
<p><b>ttylinkd.conf</b> allows the super user to determine certain parameters with <a href="/docs/linux/man/8-ttylinkd/">ttylinkd</a>(8). Current there is only one field, with the view of not extending this further (ttylinkd is about a resourceful as it is going to get).</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>#</b></dt> 
<dd>Any line beginning with the hash (#) symbol is a comment and will be ignored.</dd> 
<dt><b>sysop=&lt;user&gt;[@hostname.domain.name]</b></dt> 
<dd>The login &lt;user&gt; will be attempted to be contacted with <a href="/docs/linux/man/8-ttylinkd/">ttylinkd</a>(8) is launched. If you do not supply a hostname then the local host will be assumed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ttylinkd/">ttylinkd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Craig Small VK2XLZ &lt;csmall@small.dropbear.id.au&gt;</p>
