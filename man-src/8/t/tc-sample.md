---
title: "tc-sample(8)"
name: "tc-sample"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-sample/"
description: "sample – packet sampling tc action"
---

<p>sample – packet sampling tc action</p> <h2>SYNOPSIS</h2>
<p>tc ... action sample rate RATE group GROUP [ trunc SIZE ] [ index INDEX ]</p><p>tc ... action sample index INDEX</p><h2>DESCRIPTION</h2>
<p>The <b>sample</b> action allows sampling packets matching classifier.</p>
<p>The packets are chosen randomly according to the <b>rate</b> parameter, and are sampled using the <b>psample</b> generic netlink channel. The user can also specify packet truncation to save user-kernel traffic. Each sample includes some informative metadata about the original packet, which is sent using netlink attributes, alongside the original packet data.</p>
<p>The user can either specify the sample action parameters as presented in the first form above, or use an existing sample action using its index, as presented in the second form.</p>
 <h2>SAMPLED PACKETS METADATA FIELDS</h2>
<p>The metadata are delivered to userspace applications using the <b>psample</b> generic netlink channel, where each sample includes the following netlink attributes:</p>
<dl> 
<dt><b>PSAMPLE_ATTR_IIFINDEX</b></dt> 
<dd>The input interface index of the packet, if there is one.</dd> 
<dt><b>PSAMPLE_ATTR_OIFINDEX</b></dt> 
<dd>The output interface index of the packet. This field is not relevant on ingress sampling</dd> 
<dt><b>PSAMPLE_ATTR_ORIGSIZE</b></dt> 
<dd>The size of the original packet (before truncation)</dd> 
<dt><b>PSAMPLE_ATTR_SAMPLE_GROUP</b></dt> 
<dd>The <b>psample</b> group the packet was sent to</dd> 
<dt><b>PSAMPLE_ATTR_GROUP_SEQ</b></dt> 
<dd>A sequence number of the sampled packet. This number is incremented with each sampled packet of the current <b>psample</b> group</dd> 
<dt><b>PSAMPLE_ATTR_SAMPLE_RATE</b></dt> 
<dd>The rate the packet was sampled with  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>rate</b><i> RATE</i></dt> 
<dd>The packet sample rate. <i>RATE</i> is the expected ratio between observed packets and sampled packets. For example, <i>RATE</i> of 100 will lead to an average of one sampled packet out of every 100 observed.</dd> 
<dt><b>trunc</b><i> SIZE</i></dt> 
<dd>Upon set, defines the maximum size of the sampled packets, and causes truncation if needed</dd> 
<dt><b>group</b><i> GROUP</i></dt> 
<dd>The <b>psample</b> group the packet will be sent to. The <b>psample</b> module defines the concept of groups, which allows the user to match specific sampled packets in the case of multiple sampling rules, thus identify only the packets that came from a specific rule.</dd> 
<dt><b>index</b><i> INDEX</i></dt> 
<dd>Is a unique ID for an action. When creating new action instance, this parameter allows one to set the new action index. When using existing action, this parameter allows one to specify the existing action index. The index must 32bit unsigned integer greater than zero.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Sample one of every 100 packets flowing into interface eth0 to psample group 12:</p>
 <pre>tc qdisc add dev eth0 handle ffff: ingress
tc filter add dev eth0 parent ffff: matchall \
     action sample rate 100 group 12 index 19
</pre> <p>Use the same action instance to sample eth1 too:</p>
 <pre>tc qdisc add dev eth1 handle ffff: ingress
tc filter add dev eth1 parent ffff: matchall \
     action sample index 19
</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-matchall/">tc-matchall</a></b>(8) <b>psample</b>(1)</p>
