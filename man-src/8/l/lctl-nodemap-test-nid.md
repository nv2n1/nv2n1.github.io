---
title: "lctl-nodemap-test-nid(8)"
name: "lctl-nodemap-test-nid"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lctl-nodemap-test-nid/"
description: "lctl-nodemap_test_nid – test a nid for nodemap membership"
---

<p>lctl-nodemap_test_nid – test a nid for nodemap membership</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lctl nodemap_test_nid</code></td> <td><b>--nid</b><i> NID</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>nodemap_test_nid</b> tests <i>NID</i> for nodemap membership, and returns the name of the nodemap it belongs to.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--nid</b><i> NID</i></dt> 
<dd>The nid to test membership of.</dd>
</dl> <h2>EXAMPLES</h2>
<pre><b># lctl nodemap_test_nid --nid 192.168.10.101@tcp0</b>
<b># lctl nodemap_test_nid --nid 10.10.0.55@o2ib3</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lctl nodemap_test_nid</b> is part of the <b>lustre</b>(7) filesystem package since release 2.6.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7), <b>lctl-nodemap-activate</b>(8), <b>lctl-nodemap-add-idmap</b>(8), <b>lctl-nodemap-add-range</b>(8), <b>lctl-nodemap-del</b>(8), <b>lctl-nodemap-del-idmap</b>(8), <b>lctl-nodemap-del-range</b>(8), <b>lctl-nodemap-modify</b>(8) <b>lctl-nodemap-new</b>(8),</p>
