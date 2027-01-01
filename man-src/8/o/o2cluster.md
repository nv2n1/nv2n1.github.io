---
title: "o2cluster(8)"
name: "o2cluster"
section: "8"
letter: "o"
url: "/docs/linux/man/8-o2cluster/"
description: "o2cluster – Change cluster stack stamped on an OCFS2 file system."
---

<p>o2cluster – Change cluster stack stamped on an <i>OCFS2</i> file system.</p> <h2>SYNOPSIS</h2>
<pre><code>o2cluster [-o|--show-ondisk] [-r|--show-running] [-u|--update[=&lt;clusterstack&gt;]] [-hvVyn] [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>o2cluster</b> is used to change the cluster stack stamped on an <b>OCFS2</b> file system. It also used to list the active cluster stack and the one stamped on-disk. This utility does not expect the cluster to be online. It only updates the file system if it is reasonably assured that it is not in-use on any other node. Clean journals implies the file system is not in-use. This utility aborts if it detects even one dirty journal.</p>
<p><i>Before using this utility, the user should use other means to ensure that the volume is</i> <i>not in-use, and more importantly, not about to be put in-use</i>. While clean journals implies the file system is not in-use, there is a tiny window after the check and before the update during which another node could mount the file system using the older cluster stack.</p>
<p>If a dirty journal is detected, it implies one of two scenarios. Either the file system is mounted on another node, or, the last node to have it mounted, crashed. There is no way, short of joining the cluster, that the utility can use to differentiate between the two. Considering this utility is targeted to be used in scenarios when the user is looking to change the on-disk cluster stack, it becomes a chicken-and-egg problem.</p>
<p>If one were to run into this scenario, the user should manually re-confirm that the file system is not in-use on another node and then run <b>fsck.ocfs2(8)</b>. It will update the on-disk cluster stack to the active cluster stack, and, do a complete file system check.</p>
 <h2>SPECIFYING CLUSTER STACK</h2>
<p>The cluster stack can be specified in one of two forms. The first as <b>default</b>, denoting the original <i>classic o2cb</i> cluster stack with local heartbeat. The second as a triplet with the stack name, the cluster name and the cluster flags separated by commas. Like <b>o2cb,mycluster,global</b>.</p>
<p>The valid stack names are <b>o2cb</b>, <b>pcmk</b>, and <b>cman</b>.</p>
<p>The cluster name can be up to 16 characters. The <i>o2cb</i> stack further restricts the names to contain only alphanumeric characters.</p>
<p>The valid flags for the <i>o2cb</i> stack are <b>local</b> and <b>global</b>, denoting the two heartbeat modes. The only valid flag for the other stacks is <b>none</b>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>|<b>--show-ondisk</b></dt> 
<dd>Shows the cluster stack stamped on-disk.  </dd> 
<dt><b>-r</b>|<b>--show-running</b></dt> 
<dd>Shows the active cluster stack.  </dd> 
<dt><b>-u</b>|<b>--update</b>[=<i>&lt;clusterstack&gt;</i>]</dt> 
<dd>Updates the on-disk cluster stack with the one provided. If no cluster stack is provided, the utility detects the active cluster stack and stamps it on-disk.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version and exit.  </dd> 
<dt><b>-y, --yes</b></dt> 
<dd>Always answer Yes in interactive command line.  </dd> 
<dt><b>-n, --no</b></dt> 
<dd>Always answer No in interactive command line.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre># o2cluster -r
o2cb,myactivecluster,global
# o2cluster -o /dev/sda1
o2cb,mycluster,global
# o2cluster --update=o2cb,yourcluster,global /dev/sdb1
Changing the clusterstack from o2cb,mycluster,global to o2cb,yourcluster,global. Continue? y
Updated successfully.
</pre>
 <h2>SEE ALSO</h2>
<p><b>debugfs.ocfs2(8)</b> <b>fsck.ocfs2(8)</b> <b>fsck.ocfs2.checks(8)</b> <b>mkfs.ocfs2(8)</b> <b>mount.ocfs2(8)</b> <b>mounted.ocfs2(8)</b> <b><a href="/docs/linux/man/8-o2image/">o2image</a>(8)</b> <b><a href="/docs/linux/man/1-o2info/">o2info</a>(1)</b> <b>tunefs.ocfs2(8)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2011, 2012 Oracle. All rights reserved.</p>
