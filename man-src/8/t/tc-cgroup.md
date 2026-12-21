---
title: "tc-cgroup(8)"
name: "tc-cgroup"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tc-cgroup/"
description: "cgroup – control group based traffic control filter"
---

<p>cgroup – control group based traffic control filter</p> <h2>SYNOPSIS</h2>
<pre><code>tc filter ... cgroup [ match
    EMATCH_TREE ] [ action ACTION_SPEC ]</code></pre><h2>DESCRIPTION</h2>
<p>This filter serves as a hint to <b>tc</b> that the assigned class ID of the net_cls control group the process the packet originates from belongs to should be used for classification. Obviously, it is useful for locally generated packets only.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>action</b><i> ACTION_SPEC</i></dt> 
<dd>Apply an action from the generic actions framework on matching packets.</dd> 
<dt><b>match</b><i> EMATCH_TREE</i></dt> 
<dd>Match packets using the extended match infrastructure. See <b><a href="/docs/linux/man/8-tc-ematch/">tc-ematch</a></b>(8) for a detailed description of the allowed syntax in <i>EMATCH_TREE</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>In order to use this filter, a net_cls control group has to be created first and class as well as process ID(s) assigned to it. The following creates a net_cls cgroup named &quot;foobar&quot;:</p>
 <pre>modprobe cls_cgroup
mkdir /sys/fs/cgroup/net_cls
mount -t cgroup -onet_cls net_cls /sys/fs/cgroup/net_cls
mkdir /sys/fs/cgroup/net_cls/foobar
</pre> <p>To assign a class ID to the created cgroup, a file named <i>net_cls.classid</i> has to be created which contains the class ID to be assigned as a hexadecimal, 64bit wide number. The upper 32bits are reserved for the major handle, the remaining hold the minor. So a class ID of e.g. <b>ff:be</b> has to be written like so: <b>0xff00be</b> (leading zeroes may be omitted). To continue the above example, the following assigns class ID 1:2 to foobar cgroup:</p>
 <pre>echo 0x10002 &gt; /sys/fs/cgroup/net_cls/foobar/net_cls.classid
</pre> <p>Finally some PIDs can be assigned to the given cgroup:</p>
 <pre>echo 1234 &gt; /sys/fs/cgroup/net_cls/foobar/tasks
echo 5678 &gt; /sys/fs/cgroup/net_cls/foobar/tasks
</pre> <p>Now by simply attaching a <b>cgroup</b> filter to a <b>qdisc</b> makes packets from PIDs 1234 and 5678 be pushed into class 1:2.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tc/">tc</a></b>(8), <b><a href="/docs/linux/man/8-tc-ematch/">tc-ematch</a></b>(8), <br/> the file <i>Documentation/cgroups/net_cls.txt</i> of the Linux kernel tree</p>
