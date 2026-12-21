---
title: "tc-fw(8)"
name: "tc-fw"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-fw/"
description: "fw – fwmark traffic control filter"
---

<p>fw – fwmark traffic control filter</p> <h2>SYNOPSIS</h2>
<pre><code>tc filter ... fw [ classid
    CLASSID ] [ action ACTION_SPEC ]</code></pre><h2>DESCRIPTION</h2>
<p>the <b>fw</b> filter allows one to classify packets based on a previously set <b>fwmark</b> by <b>iptables</b>. If the masked value of the <b>fwmark</b> matches the filter's masked <b>handle</b>, the filter matches. By default, all 32 bits of the <b>handle</b> and the <b>fwmark</b> are masked. <b>iptables</b> allows one to mark single packets with the <b>MARK</b> target, or whole connections using <b>CONNMARK</b>. The benefit of using this filter instead of doing the heavy-lifting with <b>tc</b> itself is that on one hand it might be convenient to keep packet filtering and classification in one place, possibly having to match a packet just once, and on the other users familiar with <b>iptables</b> but not <b>tc</b> will have a less hard time adding QoS to their setups.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>classid</b><i> CLASSID</i></dt> 
<dd>Push matching packets to the class identified by <i>CLASSID</i>.</dd> 
<dt><b>action</b><i> ACTION_SPEC</i></dt> 
<dd>Apply an action from the generic actions framework on matching packets.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Take e.g. the following tc filter statement:</p>
 <pre>tc filter add ... handle 6 fw classid 1:1
</pre> <p>will match if the packet's <b>fwmark</b> value is <b>6</b>. This is a sample <b>iptables</b> statement marking packets coming in on eth0:</p>
 <pre>iptables -t mangle -A PREROUTING -i eth0 -j MARK --set-mark 6
</pre> <p>Specific bits of the packet's <b>fwmark</b> can be set using the <b>skbedit</b> action. For example, to only set one bit of the <b>fwmark</b> without changing any other bit:</p>
 <pre>tc filter add ... action skbedit mark 0x8/0x8
</pre> <p>The <b>fw</b> filter can then be used to match on this bit by masking the <b>handle:</b></p>
 <pre>tc filter add ... handle 0x8/0x8 fw action drop
</pre> <p>This is useful when different bits of the <b>fwmark</b> are assigned different meanings.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8), <b><a href="/docs/linux/man/8-iptables-extensions/">iptables-extensions</a></b>(8), <b><a href="/docs/linux/man/8-tc-skbedit/">tc-skbedit</a></b>(8)</p>
