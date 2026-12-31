---
title: "shorewall6-tcinterfaces(5)"
name: "shorewall6-tcinterfaces"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-tcinterfaces/"
description: "tcinterfaces – Shorewall file"
---

<p>tcinterfaces – Shorewall file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/tcinterfaces</code></pre><h2>DESCRIPTION</h2>
<p>This file lists the interfaces that are subject to simple traffic shaping. Simple traffic shaping is enabled by setting TC_ENABLED=Simple in <b>shorewall.conf</b>[1](5).</p>
<p>A note on the <i>bandwidth</i> definition used in this file:</p>

<p>•don't use a space between the integer value and the unit: 30kbit is valid while 30 kbit is not.</p>

<p>•you can use one of the following units:</p><p><b>kbps</b></p>
<p>Kilobytes per second.</p>
<p><b>mbps</b></p>
<p>Megabytes per second.</p>
<p><b>kbit</b></p>
<p>Kilobits per second.</p>
<p><b>mbit</b></p>
<p>Megabits per second.</p>
<p><b>bps</b> or <b>number</b></p>
<p>Bytes per second.</p>
<p>k or kb</p>
<p>Kilo bytes.</p>
<p>m or mb</p>
<p>Megabytes.</p> 
<p>•Only whole integers are allowed.</p>
<p>The columns in the file are as follows (where the column name is followed by a different name in parentheses, the different name is used in the alternate specification syntax).</p>
<p><b>INTERFACE</b></p>
<p>The logical name of an interface. If you run both IPv4 and IPv6 Shorewall firewalls, a given interface should only be listed in one of the two configurations.</p>
<p><b>TYPE</b> - [<b>external</b>|<b>internal</b>]</p>
<p>Optional. If given specifies whether the interface is <b>external</b> (facing toward the Internet) or <b>internal</b> (facing toward a local network) and enables SFQ flow classification.</p>
<p><b>IN-BANDWIDTH (in_bandwidth)</b> - {-|<i>bandwidth</i>[:<i>burst</i>]|~<i>bandwidth</i>[:<i>interval</i>:<i>decay_interval</i>]}</p>
<p>The incoming <i>bandwidth</i> of that interface. Please note that you are not able to do traffic shaping on incoming traffic, as the traffic is already received before you could do so. But this allows you to define the maximum traffic allowed for this interface in total, if the rate is exceeded, the packets are dropped. You want this mainly if you have a DSL or Cable connection to avoid queuing at your providers side.</p><p>If you don't want any traffic to be dropped, set this to a value to zero in which case Shorewall will not create an ingress qdisc.Must be set to zero if the REDIRECTED INTERFACES column is non-empty.</p>
<p>The optional burst option was added in Shorewall 4.4.18. The default <i>burst</i> is 10kb. A larger <i>burst</i> can help make the <i>bandwidth</i> more accurate; often for fast lines, the enforced rate is well below the specified <i>bandwidth</i>.</p>
<p>What is described above creates a rate/burst policing filter. Beginning with Shorewall 4.4.25, a rate-estimated policing filter may be configured instead. Rate-estimated filters should be used with Ethernet adapters that have Generic Receive Offload enabled by default. See <b>Shorewall FAQ 97a</b>[2].</p>
<p>To create a rate-estimated filter, precede the bandwidth with a tilde (&quot;~&quot;). The optional interval and decay_interval determine how often the rate is estimated and how many samples are retained for estimating. Please see <b>http://ace-host.stuart.id.au/russell/files/tc/doc/estimators.txt</b> for details. If not specified, the default <i>interval</i> is 250ms and the default <i>decay_interval</i> is 4sec.</p> <p>OUT-BANDWIDTH (out_bandwidth) - [<i>rate</i>[:[<i>burst</i>][:[<i>latency</i>][:[<i>peek</i>][:[<i>minburst</i>]]]]]]</p>
<p>Added in Shorewall 4.4.13. The terms are defined in <a href="/docs/linux/man/8-tc-tbf/">tc-tbf</a>(8).</p><p>Shorewall provides defaults as follows:</p>
<p><i>burst</i> - 10kb</p>
<p><i>latency</i> - 200ms</p><p>The remaining options are defaulted by <a href="/docs/linux/man/8-tc/">tc</a>(8).</p> <h2>FILES</h2>
<p>/etc/shorewall/tcinterfaces</p>
<p>/etc/shorewall6/tcinterfaces</p> <h2>SEE ALSO</h2>
<p><b>http://ace-host.stuart.id.au/russell/files/tc/doc/sch_tbf.txt</b></p>
<p><b>http://ace-host.stuart.id.au/russell/files/tc/doc/estimators.txt</b></p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 2.</dt> 
<dd>Shorewall FAQ 97a</dd>
</dl>
<p>https://shorewall.org/FAQ.htm#faq97a</p>
