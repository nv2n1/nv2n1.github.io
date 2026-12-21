---
title: "tc-htb(8)"
name: "tc-htb"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-htb/"
description: "HTB – Hierarchy Token Bucket"
---

<p>HTB – Hierarchy Token Bucket</p> <h2>SYNOPSIS</h2>
<p>tc qdisc ... dev dev ( parent classid | root) [ handle major: ] htb [ default minor-id ] [ r2q divisor ] [ offload ]</p><p>tc class ... dev dev parent major:[minor] [ classid major:minor ] htb rate rate [ ceil rate ] burst bytes [ cburst bytes ] [ prio priority ] [ quantum bytes ]</p><h2>DESCRIPTION</h2>
<p>HTB allows control of the outbound bandwidth on a given link. It allows simulating several slower links and to send different kinds of traffic on different simulated links. In both cases, you have to specify how to divide the physical link into simulated links and how to decide which simulated link to use for a given packet to be sent.</p>
<p>HTB shapes traffic based on the Token Bucket Filter algorithm which does not depend on interface characteristics and so does not need to know the underlying bandwidth of the outgoing interface.</p>
 <h2>SHAPING ALGORITHM</h2>
<p>Shaping works as documented in <b>tc-tbf (8).</b></p>
 <h2>CLASSIFICATION</h2>
<p>Within the one HTB instance many classes may exist. Each of these classes contains another qdisc, by default <b><a href="/docs/linux/man/8-tc-pfifo/">tc-pfifo</a></b>(8).</p>
<p>When enqueueing a packet, HTB starts at the root and uses various methods to determine which class should receive the data.</p>
<p>In the absence of uncommon configuration options, the process is rather easy. At each node we look for an instruction, and then go to the class the instruction refers us to. If the class found is a barren leaf-node (without children), we enqueue the packet there. If it is not yet a leaf node, we do the whole thing over again starting from that node.</p>
<p>The following actions are performed, in order at each node we visit, until one sends us to another node, or terminates the process.</p>
<dl> 
<dt>(i)</dt> 
<dd>Consult filters attached to the class. If sent to a leafnode, we are done. Otherwise, restart.</dd> 
<dt>(ii)</dt> 
<dd>If none of the above returned with an instruction, enqueue at this node.</dd>
</dl>
<p>This algorithm makes sure that a packet always ends up somewhere, even while you are busy building your configuration.</p>
 <h2>LINK SHARING ALGORITHM</h2>
<p>FIXME</p>
 <h2>QDISC</h2>
<p>The root of a HTB qdisc class tree has the following parameters:</p>

<dl> 
<dt>parent major:minor | root</dt> 
<dd>This mandatory parameter determines the place of the HTB instance, either at the <b>root</b> of an interface or within an existing class.</dd> 
<dt>handle major:</dt> 
<dd>Like all other qdiscs, the HTB can be assigned a handle. Should consist only of a major number, followed by a colon. Optional, but very useful if classes will be generated within this qdisc.</dd> 
<dt>default minor-id</dt> 
<dd>Unclassified traffic gets sent to the class with this minor-id.</dd> 
<dt>r2q divisor</dt> 
<dd>Divisor used to calculate <b>quantum</b> values for classes. Classes divide <b>rate</b> by this number. Default value is 10.</dd> 
<dt>offload</dt> 
<dd>Offload the HTB algorithm to hardware (requires driver and device support).  </dd>
</dl> <h2>CLASSES</h2>
<p>Classes have a host of parameters to configure their operation.</p>

<dl> 
<dt>parent major:minor</dt> 
<dd>Place of this class within the hierarchy. If attached directly to a qdisc and not to another class, minor can be omitted. Mandatory.</dd> 
<dt>classid major:minor</dt> 
<dd>Like qdiscs, classes can be named. The major number must be equal to the major number of the qdisc to which it belongs. Optional, but needed if this class is going to have children.</dd> 
<dt>prio priority</dt> 
<dd>In the round-robin process, classes with the lowest priority field are tried for packets first.  </dd> 
<dt>rate rate</dt> 
<dd>Maximum rate this class and all its children are guaranteed. Mandatory.  </dd> 
<dt>ceil rate</dt> 
<dd>Maximum rate at which a class can send, if its parent has bandwidth to spare. Defaults to the configured rate, which implies no borrowing  </dd> 
<dt>burst bytes</dt> 
<dd>Amount of bytes that can be burst at <b>ceil</b> speed, in excess of the configured <b>rate.</b> Should be at least as high as the highest burst of all children.  </dd> 
<dt>cburst bytes</dt> 
<dd>Amount of bytes that can be burst at 'infinite' speed, in other words, as fast as the interface can transmit them. For perfect evening out, should be equal to at most one average packet. Should be at least as high as the highest cburst of all children.  </dd> 
<dt>quantum bytes</dt> 
<dd>Number of bytes to serve from this class before the scheduler moves to the next class. Default value is <b>rate</b> divided by the qdisc <b>r2q</b> parameter. If specified, <b>r2q</b> is ignored.  </dd>
</dl> <h2>NOTES</h2>
<p>Due to Unix timing constraints, the maximum ceil rate is not infinite and may in fact be quite low. On Intel, there are 100 timer events per second, the maximum rate is that rate at which 'burst' bytes are sent each timer tick. From this, the minimum burst size for a specified rate can be calculated. For i386, a 10mbit rate requires a 12 kilobyte burst as 100*12kb*8 equals 10mbit.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8)</p>
<p>HTB website: http://luxik.cdi.cz/~devik/qos/htb/</p> <h2>AUTHOR</h2>
<p>Martin Devera &lt;devik@cdi.cz&gt;. This manpage maintained by bert hubert &lt;ahu@ds9a.nl&gt;</p>
