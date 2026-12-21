---
title: "ip-nexthop(8)"
name: "ip-nexthop"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-nexthop/"
description: "ip-nexthop – nexthop object management"
---

<p>ip-nexthop – nexthop object management</p> <h2>SYNOPSIS</h2>
<p>ip [ ip-OPTIONS ] nexthop { COMMAND | help }</p><p>ip nexthop { show | flush } SELECTOR</p><p>ip nexthop { add | replace } id ID NH</p><p>ip nexthop { get | del } id ID</p><p>ip nexthop bucket list BUCKET_SELECTOR</p><p>ip nexthop bucket get id ID index INDEX</p><p>SELECTOR := [ id ID ] [ dev DEV ] [ vrf NAME ] [ master DEV ] [ groups ] [ fdb ]</p><p>BUCKET_SELECTOR := SELECTOR | [ nhid ID ]</p><p>NH := { blackhole | [ via ADDRESS ] [ dev DEV ] [ onlink ] [ encap ENCAP ] [ fdb ] | group GROUP [ hw_stats { on | off } ] [ fdb ] [ type TYPE [ TYPE_ARGS ] ] }</p><p>ENCAP := [ ENCAP_MPLS ]</p><p>ENCAP_MPLS := mpls [ LABEL ] [ ttl TTL ]</p><p>GROUP := id[,weight[/...]</p><p>TYPE := { mpath | resilient }</p><p>TYPE_ARGS := [ RESILIENT_ARGS ]</p><p>RESILIENT_ARGS := [ buckets BUCKETS ] [ idle_timer IDLE ] [ unbalanced_timer UNBALANCED ]</p><h2>DESCRIPTION</h2>
<p><b>ip nexthop</b> is used to manipulate entries in the kernel's nexthop tables.</p>
<dl> 
<dt>ip nexthop add id ID</dt> 
<dd>add new nexthop entry</dd> 
<dt>ip nexthop replace id ID</dt> 
<dd>change the configuration of a nexthop or add new one</dd>
</dl> <dl> 
<dt><b>via</b><i> [ FAMILY ] ADDRESS</i></dt> 
<dd>the address of the nexthop router, in the address family FAMILY. Address family must match address family of nexthop instance.</dd> 
<dt><b>dev</b><i> NAME</i></dt> 
<dd>is the output device.</dd> 
<dt><b>onlink</b></dt> 
<dd>pretend that the nexthop is directly attached to this link, even if it does not match any interface prefix.</dd> 
<dt><b>encap</b><i> ENCAPTYPE ENCAPHDR</i></dt> 
<dd>attach tunnel encapsulation attributes to this route. <p><i>ENCAPTYPE</i> is a string specifying the supported encapsulation type. Namely:</p> <p> <br/> <b>mpls</b> - encapsulation type MPLS</p> <p> <br/> <i>ENCAPHDR</i> is a set of encapsulation attributes specific to the <i>ENCAPTYPE.</i></p> <p> <br/> <b>mpls</b> <br/> <i>MPLSLABEL</i> - mpls label stack with labels separated by <i>/</i></p>  <p><b>ttl</b> <i>TTL</i> - TTL to use for MPLS header or 0 to inherit from IP header</p>  </dd> 
<dt><b>group</b><i> GROUP [ </i><b>type</b><i> TYPE [ TYPE_ARGS ] ]</i></dt> 
<dd>create a nexthop group. Group specification is id with an optional weight (id,weight) and a '/' as a separator between entries. <p><i>TYPE</i> is a string specifying the nexthop group type. Namely:</p> <p> <br/> <b>mpath</b> - Multipath nexthop group backed by the hash-threshold algorithm. The default when the type is unspecified.</p> <p><b>resilient</b> - Resilient nexthop group. Group is resilient to addition and deletion of nexthops.</p>  <p> <br/> <i>TYPE_ARGS</i> is a set of attributes specific to the <i>TYPE.</i></p> <p> <br/> <b>resilient</b> <br/> <b>buckets</b> <i>BUCKETS</i> - Number of nexthop buckets. Cannot be changed for an existing group</p>  <p><b>idle_timer</b> <i>IDLE</i> - Time in seconds in which a nexthop bucket does not see traffic and is therefore considered idle. Default is 120 seconds</p> <p><b>unbalanced_timer</b> <i>UNBALANCED</i> - Time in seconds in which a nexthop group is unbalanced and is therefore considered unbalanced. The kernel will try to rebalance unbalanced groups, which might result in some flows being reset. A value of 0 means that no rebalancing will take place. Default is 0 seconds</p>  </dd> 
<dt><b>blackhole</b></dt> 
<dd>create a blackhole nexthop</dd> 
<dt><b>fdb</b></dt> 
<dd>nexthop and nexthop groups for use with layer-2 fdb entries. A fdb nexthop group can only have fdb nexthops. Example: Used to represent a vxlan remote vtep ip. layer-2 vxlan fdb entry pointing to an ecmp nexthop group containing multiple remote vtep ips.</dd>
</dl> 
<dl> 
<dt>ip nexthop delete id ID</dt> 
<dd>delete nexthop with given id.  </dd> 
<dt>ip nexthop show</dt> 
<dd>show the contents of the nexthop table or the nexthops selected by some criteria.</dd>
</dl> <dl> 
<dt><b>dev</b><i> DEV </i></dt> 
<dd>show the nexthops using the given device.</dd> 
<dt><b>vrf</b><i> NAME </i></dt> 
<dd>show the nexthops using devices associated with the vrf name</dd> 
<dt><b>master</b><i> DEV </i></dt> 
<dd>show the nexthops using devices enslaved to given master device</dd> 
<dt><b>groups</b></dt> 
<dd>show only nexthop groups</dd> 
<dt><b>fdb</b></dt> 
<dd>show only fdb nexthops and nexthop groups</dd>
</dl> <dl> 
<dt>ip nexthop flush</dt> 
<dd>flushes nexthops selected by some criteria. Criteria options are the same as show.  </dd> 
<dt>ip nexthop get id ID</dt> 
<dd>get a single nexthop by id  </dd> 
<dt>ip nexthop bucket show</dt> 
<dd>show the contents of the nexthop bucket table or the nexthop buckets selected by some criteria.</dd>
</dl> <dl> 
<dt><b>id</b><i> ID </i></dt> 
<dd>show the nexthop buckets that belong to a nexthop group with a given id</dd> 
<dt><b>nhid</b><i> ID </i></dt> 
<dd>show the nexthop buckets that hold a nexthop with a given id</dd> 
<dt><b>dev</b><i> DEV </i></dt> 
<dd>show the nexthop buckets using the given device</dd> 
<dt><b>vrf</b><i> NAME </i></dt> 
<dd>show the nexthop buckets using devices associated with the vrf name</dd> 
<dt><b>master</b><i> DEV </i></dt> 
<dd>show the nexthop buckets using devices enslaved to given master device</dd>
</dl> 
<dl> 
<dt>ip nexthop bucket get id ID index INDEX</dt> 
<dd>get a single nexthop bucket by nexthop group id and bucket index  </dd>
</dl> <h2>EXAMPLES</h2>
<p>ip nexthop ls</p>
<p>Show all nexthop entries in the kernel.</p>
<p>ip nexthop add id 1 via 192.168.1.1 dev eth0</p>
<p>Adds an IPv4 nexthop with id 1 using the gateway 192.168.1.1 out device eth0.</p>
<p>ip nexthop add id 2 encap mpls 200/300 via 10.1.1.1 dev eth0</p>
<p>Adds an IPv4 nexthop with mpls encapsulation attributes attached to it.</p>
<p>ip nexthop add id 3 group 1/2</p>
<p>Adds a nexthop with id 3. The nexthop is a group using nexthops with ids 1 and 2 at equal weight.</p>
<p>ip nexthop add id 4 group 1,5/2,11</p>
<p>Adds a nexthop with id 4. The nexthop is a group using nexthops with ids 1 and 2 with nexthop 1 at weight 5 and nexthop 2 at weight 11.</p>
<p>ip nexthop add id 5 via 192.168.1.2 fdb</p>
<p>Adds a fdb nexthop with id 5.</p>
<p>ip nexthop add id 7 group 5/6 fdb</p>
<p>Adds a fdb nexthop group with id 7. A fdb nexthop group can only have fdb nexthops.</p>
<p>ip nexthop add id 10 group 1/2 type resilient buckets 32</p>
<p>Add a resilient nexthop group with id 10 and 32 nexthop buckets.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by David Ahern &lt;dsahern@kernel.org&gt;</p>
