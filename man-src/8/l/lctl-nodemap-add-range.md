---
title: "lctl-nodemap-add-range(8)"
name: "lctl-nodemap-add-range"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-add-range/"
description: "lctl-nodemap_add_range – define a range of NIDs for a nodemap"
---

<p>lctl-nodemap_add_range – define a range of NIDs for a nodemap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_add_range</code></td> <td>or</td> </tr>
</table><table> <tr> <td><code>lctl nodemap add_range</code></td> <td><b>--name</b><i> NODEMAP_NAME</i> <b>--range</b><i> NID_RANGE</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_add_range</b> adds a range of NIDs to an existing nodemap. The NID range cannot overlap with an existing NID range except with a dynamic overlay range. Clients with NIDs that fall into the new range will be moved into the given nodemap and any future RPCs will be subject to the properties configured for that nodemap.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name</b><i> NODEMAP_NAME</i></dt> 
<dd>The name of the nodemap that this range should be added to.</dd> 
<dt><b>--range</b><i> NID_RANGE</i></dt> 
<dd>The NID range that should be added to the nodemap. The syntax for the range is the same as the rootsquash syntax, with the added constraint that the range must be contiguous.</dd>
</dl> <h2>Formal LNet NID Range Definition</h2>
<pre>NID_RANGE    :== ADDR_RANGE@NET
ADDR_RANGE   :== '*' | NETMASK | IPV6_ADDR | IPADDR_RANGE | NUM_RANGE
IPADDR_RANGE :== NUM_RANGE.NUM_RANGE.NUM_RANGE.NUM_RANGE
NUM_RANGE    :== NUMBER | EXPR_LIST
EXPR_LIST    :== '['RANGE_EXPR[,RANGE_EXPR]']'
RANGE_EXPR   :== NUMBER | MIN-MAX | MIN-MAX/SKIP
NET          :== NET_TYPE[NUMBER]
NET_TYPE     :== &quot;lo&quot; | &quot;tcp&quot; | &quot;o2ib&quot; | &quot;ptlf&quot; | &quot;gni&quot; | &quot;gip&quot; | &quot;kfi&quot;
NUMBER       :== NONNEGATIVE_DECIMAL | HEXADECIMAL
</pre>
<p>Where <i>NETMASK</i> is an IPv4 or IPv6 network mask in CIDR notation, <i>IPV6_ADDR</i> is a single IPv6 address, <i>MIN</i>-<i>MAX</i>/<i>SKIP</i> indicates a sequence of numbers starting at <i>MIN</i> and incrementing by <i>SKIP</i> each time until no larger than <i>MAX</i>, and <i>MIN</i>-<i>MAX</i> is equivalent to <i>MIN</i>-<i>MAX</i>/<i>1</i>.</p> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_add_range --name remotesite --range 192.168.1.[1-254]@tcp</b>
<b># lctl nodemap_add_range --name othersite --range 192.168.2.[1-254]@tcp</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_add_range</b> is part of the <b>lustre</b>(7) filesystem package since release 2.6.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
