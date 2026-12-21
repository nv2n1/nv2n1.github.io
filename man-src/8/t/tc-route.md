---
title: "tc-route(8)"
name: "tc-route"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-route/"
description: "route – route traffic control filter"
---

<p>route – route traffic control filter</p> <h2>SYNOPSIS</h2>
<pre><code>tc filter ... route [ from
    REALM | fromif TAG ] [ to REALM ] [
    classid CLASSID ] [ action ACTION_SPEC ]</code></pre><h2>DESCRIPTION</h2>
<p>Match packets based on routing table entries. This filter centers around the possibility to assign a <b>realm</b> to routing table entries. For any packet to be classified by this filter, a routing table lookup is performed and the returned <b>realm</b> is used to decide on whether the packet is a match or not.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>action</b><i> ACTION_SPEC</i></dt> 
<dd>Apply an action from the generic actions framework on matching packets.</dd> 
<dt><b>classid</b><i> CLASSID</i></dt> 
<dd>Push matching packets into the class identified by <i>CLASSID</i>.</dd> 
<dt><b>from</b><i> REALM</i></dt> 
 
<dt><b>fromif</b><i> TAG</i></dt> 
<dd>Perform source route lookups. <i>TAG</i> is the name of an interface which must be present on the system at the time of <b>tc</b> invocation.</dd> 
<dt><b>to</b><i> REALM</i></dt> 
<dd>Match if normal (i.e., destination) routing returns the given <i>REALM</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Consider the subnet 192.168.2.0/24 being attached to eth0:</p>
 <pre>ip route add 192.168.2.0/24 dev eth0 realm 2
</pre> <p>The following <b>route</b> filter will then match packets from that subnet:</p>
 <pre>tc filter add ... route from 2 classid 1:2
</pre> <p>and pass packets on to class 1:2.</p> <h2>NOTES</h2>
<p>Due to implementation details, <b>realm</b> values must be in a range from 0 to 255, inclusive. Alternatively, a verbose name defined in /etc/iproute2/rt_realms may be given instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-ip-route/">ip-route</a></b>(8)</p>
