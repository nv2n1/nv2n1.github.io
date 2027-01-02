---
title: "dsc-datatool-generator-client_subnet_authority(7)"
name: "dsc-datatool-generator-client_subnet_authority"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dsc-datatool-generator-client_subnet_authority/"
description: "client_subnet_authority – Generates network authority information (RIR) based on client subnet."
---

<p>client_subnet_authority – Generates network authority information (RIR) based on client subnet.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dsc-datatool</code></td> <td><b>--generator</b> <i>&quot;;client_subnet_authority;&lt;options...&gt;&quot;</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This generator will lookup the network authority (RIR) based network information in the <i>client_subnet</i> dataset and generate a new dataset <i>client_subnet_authority</i>.</p>
<p>The network authority lookup will be done from imports of CSV files or by fetching the required data from IANA.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>csv</b>=&lt;files&gt;</dt> 
<dd>Read the network authority information from the given <i>file(s)</i>. This option can be a single file, a list of comma separated files or given multiple times.</dd> 
<dt><b>fetch</b>=yes</dt> 
<dd>Fetch the network authority information from IANA IP address space registry for IPv4 and IPv6.</dd> 
<dt><b>urlv4</b>=url</dt> 
<dd>URL for IANA IPv4 address space registry, default to <i>https://www.iana.org/assignments/ipv4-address-space/ipv4-address-space.csv</i>.</dd> 
<dt><b>urlv6</b>=url</dt> 
<dd>URL for IANA IPv6 address space registry, default to <i>https://www.iana.org/assignments/ipv6-unicast-address-assignments/ipv6-unicast-address-assignments.csv</i>.</dd> 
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
