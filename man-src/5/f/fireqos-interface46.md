---
title: "fireqos-interface46(5)"
name: "fireqos-interface46"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fireqos-interface46/"
description: "fireqos-interface – create an interface definition"
---

<p>fireqos-interface – create an interface definition</p> <h2>SYNOPSIS</h2>
<p>{ interface | interface4 } device name direction [optional-class-params] { rate | commit | min } speed</p><p>interface46 ...</p><p>interface6 ...</p><h2>DESCRIPTION</h2>
<p>Writing interface or interface4 applies traffic shaping rules only to IPv4 traffic.</p>
<p>Writing interface6 applies traffic shaping rules only to IPv6 traffic.</p>
<p>Writing interface46 applies traffic shaping rules to both IPv4 and IPv6 traffic.</p>
<p>The actual traffic shaping behaviour of a class is defined by adding classes. See fireqos-class(5).</p> <p><b>Note</b></p>
<p>To achieve best results with incoming traffic shaping, you should not use 100% of the available bandwidth at the interface level.</p>
<p>If you use all there is, at 100% utilisation of the link, the neighbour routers will start queuing packets. This will destroy prioritisation. Try 85% or 90% instead.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>This is the interface name as shown by ip link show (e.g. eth0, ppp1, etc.)</dd> 
<dt><i>name</i></dt> 
<dd>This is a single-word name for this interface and is used for retrieving status information later.</dd> 
<dt><i>direction</i></dt> 
<dd>If set to input, traffic coming in to the interface is shaped.</dd>
</dl> <p>If set to output, traffic going out via the interface is shaped.</p>
<p>if set to bidirectional traffic for both input and output can be shaped. If you need to differentiate input and output parameters per statements within the interface, you can prefix them with input or output like this:</p>
<dl> 
 
<dd> <pre>interface eth0 lan bidirectional ...
    class voip input commit 1Mbit output commit 2Mbit ...
    </pre> </dd>
</dl> <dl> 
<dt><i>optional-class-params</i></dt> 
<dd>For a list of optional class parameters which can be applied to an interface, see fireqos-params-class(5).</dd> 
<dt><i>speed</i></dt> 
<dd>For an interface, the committed <i>speed</i> must be specified with the rate option. The speed can be expressed in any of the units described in fireqos.conf(5).</dd>
</dl> <h2>EXAMPLES</h2>
<p>To create an input policy on eth0, capable of delivering up to 1Gbit of traffic:</p>
<dl> 
 
<dd> <pre>interface eth0 lan-in input rate 1Gbit
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>fireqos.conf(5) - FireQOS configuration file</dd> 
<dt>•</dt> 
<dd>fireqos-class(5) - QOS class definition</dd> 
<dt>•</dt> 
<dd>fireqos-params-class(5) - QOS class parameters</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/fireqos-manual.pdf">FireQOS Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireQOS Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
