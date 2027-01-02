---
title: "flow6(1)"
name: "flow6"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flow6/"
description: "flow6 – A security assessment tool for the IPv6 Flow Label field"
---

<p>flow6 – A security assessment tool for the IPv6 Flow Label field</p> <h2>SYNOPSIS</h2>
<pre><code>flow6 [-i INTERFACE] -d DST_ADDR [-S LINK_SRC_ADDR] [-D LINK_DST_ADDR] [-s SRC_ADDR[/LEN]] [-A HOP_LIMIT] [-P PROTOCOL] [-p PORT] [-W] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>flow6</b> performs a security assessment of the Flow Label generation policy of a target node. It is part of the SI6 Networks' IPv6 Toolkit: a security assessment suite for the IPv6 protocols.</p>
<p><b>flow6</b> sends a number of probe packets to the target node, and samples the Flow Label values of the corresponding response packets. Based on the sampled values, it tries to infer the Flow Label generation policy of the target.</p>
<p>The tool will first send a number of probe packets from single IPv6 address, such that the per-destination policy is determined. The tool will then send probe packets from random IPv6 addresses (from the same prefix as the first probes) such that the &quot;global&quot; Flow Label generation policy can be determined.</p>
<p>The tool computes the expected value and the standard deviation of the difference between consecutive-sampled Flow Label values (Labeln - Labeln-1) with the intent of inferring the Flow Label generation algorithm of the target node.</p>
<p>If the standard deviation of [Labeln - Labeln-1] is 0, the Flow Label is assumed to be set to a constant value, and the corresponding value is informed to the user. For small values of the standard deviation, the Flow Label is assumed to be a monotonically-increasing function with increments of the &quot;expected value&quot;, and such &quot;expected value&quot; together with the standard deviation, are informed to the user. For large values of the standard deviation, the Flow Label is assumed to be randomized, and the expected value and standard deviation are informed to the user, as indicators of the &quot;quality&quot; of the Flow Label generation algorithm.</p>
 <h2>OPTIONS</h2>
<p><b>flow6</b> takes it parameters as command-line options. Each of the options can be specified with a short name (one character preceded with the hyphen character, as e.g. &quot;-i&quot;) or with a long name (a string preceded with two hyphen characters, as e.g. &quot;--interface&quot;).</p>

<dl> 
<dt><b>-i </b><i>INTERFACE</i><b>, --interface </b><i>INTERFACE</i></dt> 
<dd>This option specifies the network interface that the tool will use. If the destination address (&quot;-d&quot; option) is a link-local address, the interface must be explicitly specified. The interface may also be specified alon with a destination address, with the &quot;-d&quot; option.  </dd> 
<dt><b>-s </b><i>SRC_ADDR</i><b>, --src-address </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 source address (or IPv6 prefix) to be used for the Source Address of the probe packets. If an IPv6 prefix is specified, the IPv6 Source Address of the ICMPv6 packets will be randomized from that prefix.</p>  </dd> 
<dt><b>-d </b><i>DST_ADDR</i><b>, --dst-address </b><i>DST_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 Destination Address of the target node. This option cannot be left unspecified.</p>  </dd> 
<dt><b>-A </b><i>HOP_LIMIT</i><b>, --hop-limit </b><i>HOP_LIMIT</i></dt> 
<dd> <p>This option specifies the Hop Limit to be used for the IPv6 packets. By default, the Hop Limit is randomized.</p>  </dd> 
<dt><b>-S </b><i>SRC_LINK_ADDR</i><b>, --src-link-address </b><i>SRC_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Source Address of the probe packets (currently, only Ethernet is supported). If left unspecified, the link-layer Source Address of the packets is set to the real link-layer address of the network interface.</p>  </dd> 
<dt><b>-D </b><i>DST_LINK_ADDR</i><b>, --dst-link-address </b><i>DST_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Destination Address of the probe packets (currently, only Ethernet is supported). By default, the link-layer Destination Address is automatically set to the link-layer address of the destination host (for on-link destinations) or to the link-layer address of the first-hop router.</p>  </dd> 
<dt><b>-P </b><i>PROTOCOL</i><b>, --protocol </b><i>PROTOCOL</i></dt> 
<dd> <p>This option specifies the protocol type of the probe packets. Currently, both &quot;UDP&quot; and &quot;TCP&quot; are supported. If this option is left unspecified, the protocol type defaults to &quot;TCP&quot;.</p>  </dd> 
<dt><b>-p </b><i>PORT</i><b>, --dst-port </b><i>PORT</i></dt> 
<dd> <p>This option specifies the Destination Port of the probe packets. If left unspecified, the Destination Port defaults to &quot;80&quot; when the IPv6 payload is TCP, and to 53 if the IPv6 payload is UDP.</p> <p>Note: Since it is vital for the tool to receive response packets to be able to infer the Flow Label algorithm of the target, the protocol type and Destination Port should be carefully selected (i.e., the corresponding protocol and Destination Port should not be filter, and the target should respond to packets sent to that protocol/port).</p>  </dd> 
<dt><b>-W, --flow-label-policy</b></dt> 
<dd>This option instructs the tool to determine the Flow Label generation policy. As of this version of the tool, this option must be specified.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd> <p>This option instructs the flow6 tool to be verbose. If this option is set twice, the tool is &quot;very verbose&quot;, and outputs the sampled Flow Label values (in addition to other information).</p>  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd> <p>Print help information for the <b>flow6</b> tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>flow6</b> tool.</p>
<p><b>Example #1</b></p>
<p># flow6 -i eth0 --flow-label-policy -d fe80::1 -v</p>
<p>Assess the Flow Label generation policy of the host &quot;fe80::1&quot;, using the network interface &quot;eth0&quot;. Probe packets are TCP segments directed to port 80 (default). Be verbose. In this example, since the IPv6 destination address is a link-local address, the network interface ccard must be explicitly specified.</p>
<p><b>Example #2</b></p>
<p># flow6 -d 2001:db8::1 --flow-label-policy -P TCP -p 22 -vv</p>
<p>Assess the Flow Label generation policy of the host &quot;2001:db8::1&quot;. Probe packets are TCP segments directed to port 22. Be very verbose (i.e., list the sampled Flow Label values).</p>
 <h2>AUTHOR</h2>
<p>The <b>flow6</b> tool and the corresponding manual pages were produced by Fernando Gont &lt;fgont@si6networks.com&gt; for SI6 Networks &lt;http://www.si6networks.com&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
