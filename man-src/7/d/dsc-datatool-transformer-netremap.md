---
title: "dsc-datatool-transformer-netremap(7)"
name: "dsc-datatool-transformer-netremap"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dsc-datatool-transformer-netremap/"
description: "NetRemap – Remap network addresses to other ranges/subnets."
---

<p>NetRemap – Remap network addresses to other ranges/subnets.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dsc-datatool</code></td> <td><b>--transform</b> <i>&quot;;NetRemap;&lt;dataset&gt;;&lt;options...&gt;&quot;</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This transformer can remap network ranges on IP addresses and subnets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>dataset</b></dt> 
<dd>See <i>dsc-datatool</i>(1) on how to specify which dataset(s) to run the transformer on.</dd> 
<dt><b>net</b>=&lt;network&gt;</dt> 
<dd>The network to remap both IPv4 and IPv6 addresses and networks, specify only the number in a short-form network (e.g. &quot;/&lt;network&gt;&quot;).</dd> 
<dt><b>v4net</b>=&lt;network&gt;</dt> 
<dd>The IPv4 network to use for IPv4 addresses and networks, default to <i>net</i> if that is specified.</dd> 
<dt><b>v6net</b>=&lt;network&gt;</dt> 
<dd>The IPv6 network to use for IPv6 addresses and networks, default to <i>net</i> if that is specified.</dd> 
<dt><b>nonstrict</b>=&lt;value&gt;</dt> 
<dd>If set (to any value) then a non-strict mode is enabled which will disregard any bad data in the dataset, skipping it completely. Default is strict mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dsc-datatool</b>(1)</p> <h2>AUTHORS</h2>
<p>Jerry Lundström, DNS-OARC</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/tools/dsc</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://github.com/DNS-OARC/dsc-datatool/issues</i></p>
<p>For question and help please use:</p>

<p><i>https://lists.dns-oarc.net/mailman/listinfo/dsc</i></p>
