---
title: "tc-police(8)"
name: "tc-police"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-police/"
description: "police – policing action"
---

<p>police – policing action</p> <h2>SYNOPSIS</h2>
<p>tc ... action police [ rate RATE burst BYTES[/BYTES] ] [ pkts_rate RATE pkts_burst PACKETS] [ mtu BYTES[/BYTES] ] [ peakrate RATE ] [ overhead BYTES ] [ linklayer TYPE ] [ CONTROL ]</p><p>tc ... filter ... [ estimator SAMPLE AVERAGE ] action police avrate RATE [ CONTROL ]</p><p>CONTROL := conform-exceed EXCEEDACT[/NOTEXCEEDACT</p><p>EXCEEDACT/NOTEXCEEDACT := { pipe | ok | reclassify | drop | continue | goto chain CHAIN_INDEX }</p><h2>DESCRIPTION</h2>
<p>The <b>police</b> action allows limiting of the byte or packet rate of traffic matched by the filter it is attached to.</p>
<p>There are two different algorithms available to measure the byte rate: The first one uses an internal dual token bucket and is configured using the <b>rate</b>, <b>burst</b>, <b>mtu</b>, <b>peakrate</b>, <b>overhead</b> and <b>linklayer</b> parameters. The second one uses an in-kernel sampling mechanism. It can be fine-tuned using the <b>estimator</b> filter parameter.</p>
<p>There is one algorithm available to measure packet rate and it is similar to the first algorithm described for byte rate. It is configured using the <b>pkt_rate</b> and <b>pkt_burst</b> parameters.</p>
<p>At least one of the <b>rate</b> and <b>pkt_rate</b> parameters must be configured.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>rate</b><i> RATE</i></dt> 
<dd>The maximum byte rate of packets passing this action. Those exceeding it will be treated as defined by the <b>conform-exceed</b> option.</dd> 
<dt><b>burst</b><i> BYTES[<b>/</b><i>BYTES</i>]</i></dt> 
<dd>Set the maximum allowed burst in bytes, optionally followed by a slash ('/') sign and cell size which must be a power of 2.</dd> 
<dt><b>pkt_rate</b><i> RATE</i></dt> 
<dd>The maximum packet rate or packets passing this action. Those exceeding it will be treated as defined by the <b>conform-exceed</b> option.</dd> 
<dt><b>pkt_burst</b><i> PACKETS</i></dt> 
<dd>Set the maximum allowed burst in packets.</dd> 
<dt><b>mtu</b><i> BYTES[<b>/</b><i>BYTES</i>]</i></dt> 
<dd>This is the maximum packet size handled by the policer (larger ones will be handled like they exceeded the configured rate). Setting this value correctly will improve the scheduler's precision. Value formatting is identical to <b>burst</b> above. Defaults to unlimited.</dd> 
<dt><b>peakrate</b><i> RATE</i></dt> 
<dd>Set the maximum bucket depletion rate, exceeding <b>rate</b>.</dd> 
<dt><b>avrate</b><i> RATE</i></dt> 
<dd>Make use of an in-kernel bandwidth rate estimator and match the given <i>RATE</i> against it.</dd> 
<dt><b>overhead</b><i> BYTES</i></dt> 
<dd>Account for protocol overhead of encapsulating output devices when computing <b>rate</b> and <b>peakrate</b>.</dd> 
<dt><b>linklayer</b><i> TYPE</i></dt> 
<dd>Specify the link layer type. <i>TYPE</i> may be one of <b>ethernet</b> (the default), <b>atm</b> or <b>adsl</b> (which are synonyms). It is used to align the precomputed rate tables to ATM cell sizes, for <b>ethernet</b> no action is taken.</dd> 
<dt><b>estimator</b><i> SAMPLE AVERAGE</i></dt> 
<dd>Fine-tune the in-kernel packet rate estimator. <i>SAMPLE</i> and <i>AVERAGE</i> are time values and control the frequency in which samples are taken and over what timespan an average is built.</dd> 
<dt><b>conform-exceed</b><i> EXCEEDACT[<b>/</b><i>NOTEXCEEDACT</i>]</i></dt> 
<dd>Define how to handle packets which exceed or conform the configured bandwidth limit. Possible values are:</dd>
</dl> <dl> 
<dt>continue</dt> 
<dd>Don't do anything, just continue with the next action in line.</dd> 
<dt>drop</dt> 
<dd>Drop the packet immediately.</dd> 
<dt>shot</dt> 
<dd>This is a synonym to <b>drop</b>.</dd> 
<dt>ok</dt> 
<dd>Accept the packet. This is the default for conforming packets.</dd> 
<dt>pass</dt> 
<dd>This is a synonym to <b>ok</b>.</dd> 
<dt>reclassify</dt> 
<dd>Treat the packet as non-matching to the filter this action is attached to and continue with the next filter in line (if any). This is the default for exceeding packets.</dd> 
<dt>pipe</dt> 
<dd>Pass the packet to the next action in line.</dd>
</dl> <h2>EXAMPLES</h2>
<p>A typical application of the police action is to enforce ingress traffic rate by dropping exceeding packets. Although better done on the sender's side, especially in scenarios with lack of peer control (e.g. with dial-up providers) this is often the best one can do in order to keep latencies low under high load. The following establishes input bandwidth policing to 1mbit/s using the <b>ingress</b> qdisc and <b>u32</b> filter:</p>
 <pre># tc qdisc add dev eth0 handle ffff: ingress
# tc filter add dev eth0 parent ffff: u32 \
	match u32 0 0 \
	police rate 1mbit burst 100k
</pre> <p>As an action can not live on it's own, there always has to be a filter involved as link between qdisc and action. The example above uses <b>u32</b> for that, which is configured to effectively match any packet (passing it to the <b>police</b> action thereby).</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8)</p>
