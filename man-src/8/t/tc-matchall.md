---
title: "tc-matchall(8)"
name: "tc-matchall"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-matchall/"
description: "matchall – traffic control filter that matches every packet"
---

<p>matchall – traffic control filter that matches every packet</p> <h2>SYNOPSIS</h2>
<pre><code>tc filter ... matchall [ skip_sw |
    skip_hw ] [ action ACTION_SPEC ] [ classid
    CLASSID ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>matchall</b> filter allows one to classify every packet that flows on the port and run a action on it.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>action</b><i> ACTION_SPEC</i></dt> 
<dd>Apply an action from the generic actions framework on matching packets.</dd> 
<dt><b>classid</b><i> CLASSID</i></dt> 
<dd>Push matching packets into the class identified by <i>CLASSID</i>.</dd> 
<dt><b>skip_sw</b></dt> 
<dd>Do not process filter by software. If hardware has no offload support for this filter, or TC offload is not enabled for the interface, operation will fail.</dd> 
<dt><b>skip_hw</b></dt> 
<dd>Do not process filter by hardware.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To create ingress mirroring from port eth1 to port eth2:</p> <pre>tc qdisc  add dev eth1 handle ffff: clsact
tc filter add dev eth1 ingress                \
        matchall skip_sw                      \
        action mirred egress mirror           \
        dev eth2
</pre> <p>The first command creates a clsact qdisc with handle <b>ffff:</b> on device <b>eth1</b> where the second command attaches a matchall filters on it that mirrors the packets to device eth2 for ingress.</p>
<p>To create egress mirroring from port eth1 to port eth2:</p> <pre>tc qdisc add dev eth1 handle ffff: clsact
tc filter add dev eth1 egress                  \
        matchall skip_sw                       \
        action mirred egress mirror            \
        dev eth2
</pre> <p>The first command creates a clsact qdisc with handle <b>ffff:</b> on device <b>eth1</b> where the second command attaches a matchall filters on it that mirrors the packets to device eth2 for egress.</p>
<p>To sample one of every 100 packets flowing into interface eth0 to psample group 12:</p> <pre>tc qdisc add dev eth0 handle ffff: ingress
tc filter add dev eth0 parent ffff: matchall \
     action sample rate 100 group 12
</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8),</p>
