---
title: "tc-nat(8)"
name: "tc-nat"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-nat/"
description: "nat – stateless native address translation action"
---

<p>nat – stateless native address translation action</p> <h2>SYNOPSIS</h2>
<p>tc ... action nat DIRECTION OLD NEW</p><p>DIRECTION := { ingress | egress }</p><p>OLD := IPV4_ADDR_SPEC</p><p>NEW := IPV4_ADDR_SPEC</p><p>IPV4_ADDR_SPEC := { default | any | all | in_addr[/{prefix|netmask}]</p><h2>DESCRIPTION</h2>
<p>The <b>nat</b> action allows one to perform NAT without the overhead of conntrack, which is desirable if the number of flows or addresses to perform NAT on is large. This action is best used in combination with the <b>u32</b> filter to allow for efficient lookups of a large number of stateless NAT rules in constant time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>ingress</b></dt> 
<dd>Translate destination addresses, i.e. perform DNAT.</dd> 
<dt><b>egress</b></dt> 
<dd>Translate source addresses, i.e. perform SNAT.</dd> 
<dt><i>OLD</i></dt> 
<dd>Specifies addresses which should be translated.</dd> 
<dt><i>NEW</i></dt> 
<dd>Specifies addresses which <i>OLD</i> should be translated into.</dd>
</dl> <h2>NOTES</h2>
<p>The accepted address format in <i>OLD</i> and <i>NEW</i> is quite flexible. It may either consist of one of the keywords <b>default</b>, <b>any</b> or <b>all</b>, representing the all-zero IP address or a combination of IP address and netmask or prefix length separated by a slash (<b>/</b>) sign. In any case, the mask (or prefix length) value of <i>OLD</i> is used for <i>NEW</i> as well so that a one-to-one mapping of addresses is assured.</p>
<p>Address translation is done using a combination of binary operations. First, the original (source or destination) address is matched against the value of <i>OLD</i>. If the original address fits, the new address is created by taking the leading bits from <i>NEW</i> (defined by the netmask of <i>OLD</i>) and taking the remaining bits from the original address.</p>
<p>There is rudimental support for upper layer protocols, namely TCP, UDP and ICMP. While for the first two only checksum recalculation is performed, the action also takes care of embedded IP headers in ICMP packets by translating the respective address therein, too.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8)</p>
