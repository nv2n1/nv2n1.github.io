---
title: "mcfirst(1)"
name: "mcfirst"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcfirst/"
description: "mcfirst – check if you can receive IPv4/IPv6 multicast"
---

<p>mcfirst – check if you can receive IPv4/IPv6 multicast</p> <h2>SYNOPSIS</h2>
<pre><code>mcfirst [ -46vr ] [ -I interface ] [ -c count ] [ -t time ] [ source ] group port</code></pre><h2>DESCRIPTION</h2>
<p><b>mcfirst</b> can be used to check whether one can receive multicast packets from a host. The host may send any type of multicast packets, any application, IPv4 or IPv6, ASM or SSM. <b>mcfirst</b> joins the specified (source) and group, and listens to the specified port. <b>mcfirst will by default exit when the first packet is received, and print how long it waited.</b></p> <h2>OPTIONS</h2>
<p>The options are as follows.</p>
<dl> 
<dt><b>-4</b></dt> 
<dd>Force IPv4</dd> 
<dt><b>-6</b></dt> 
<dd>Force IPv6</dd> 
<dt><b>-v</b></dt> 
<dd>Print version</dd> 
<dt><b>-r</b></dt> 
<dd>Print rate information only</dd> 
<dt><b>-I</b> <i>interface</i></dt> 
<dd>Interface to join on</dd> 
<dt><b>-c</b> <i>count</i></dt> 
<dd>Stop after receiving <i>count</i> packets. Default is 1 unless time limit is specified</dd> 
<dt><b>-t</b> <i>time</i></dt> 
<dd>Exit after <i>time</i> seconds. Default is to exit after the first packet. If both <i>count</i> and <i>time</i> are specified, mcfirst will exit as soon as one of them is satisfied.</dd>
</dl> <h2>SEE ALSO</h2>
<p>ssmping(1) a tool for checking whether can receive SSM.</p>
<dl> 
<dt>dbeacon(1) a distributed beacon multicast implementation.</dt> 

</dl> <h2>BUGS</h2>
<p>Please report them to Stig Venaas &lt;venaas@uninett.no&gt;, the author of this tool.</p> <h2>HISTORY</h2>
<p><b>mcfirst</b> was developed by Stig Venaas during the early days of the m6bone, the IPv6 multicast backbone.</p>
