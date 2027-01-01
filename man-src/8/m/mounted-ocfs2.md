---
title: "mounted.ocfs2(8)"
name: "mounted-ocfs2"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mounted-ocfs2/"
description: "mounted.ocfs2 – Detects all OCFS2 volumes on a system."
---

<p>mounted.ocfs2 – Detects all <i>OCFS2</i> volumes on a system.</p> <h2>SYNOPSIS</h2>
<pre><code>mounted.ocfs2 [-d] [-f] [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>mounted.ocfs2</b> is used to detect <i>OCFS2</i> volume(s) on a system. When run without specifying a <i>device</i>, it scans all the partitions listed in /proc/partitions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Lists the <i>OCFS2</i> volumes along with their labels and uuids. It also lists the cluster stack, cluster name and the cluster flags. The possible cluster stacks are <b>o2cb</b>, <b>pcmk</b> and <b>cman</b>. <b>None</b> indicates a local mount or a non-clustered volume. A <b>G</b> cluster flag indicates <i>global-heartbeat</i> for the <b>o2cb</b> cluster stack.  </dd> 
<dt><b>-f</b></dt> 
<dd>Lists the <i>OCFS2</i> volumes along with the list of nodes that have mounted the volume.  </dd>
</dl> <h2>NOTES</h2>
<p>As this utility gathers information without taking any cluster locks, the information listed in the full detect mode could be stale. This is only problematic for volumes that were not cleanly umounted by the last node. Such volumes will show up mounted (as per this utility) on one or more nodes but are in fact not mounted on any node. Such volumes are awaiting slot-recovery which is auto-performed on the next mount (or file system check).</p>
 <h2>EXAMPLES</h2>
<p>To view the list of <i>OCFS2</i> volumes, do:</p>

<pre># mounted.ocfs2 -d
Device     Stack  Cluster     F  UUID                              Label
/dev/sdc1  None                  23878C320CF3478095D1318CB5C99EED  localmount
/dev/sdd1  o2cb   webcluster  G  8AB016CD59FC4327A2CDAB69F08518E3  webvol
/dev/sdg1  o2cb   webcluster  G  77D95EF51C0149D2823674FCC162CF8B  logsvol
/dev/sdh1  o2cb   webcluster  G  BBA1DBD0F73F449384CE75197D9B7098  scratch
/dev/sdk1  o2cb   webcluster  G  DCDA2845177F4D59A0F2DCD8DE507CC3  hb1
</pre>
<p>To view the list of nodes that have potentially (see notes) mounted the <i>OCFS2</i> volumes, do:</p>

<pre># mounted.ocfs2 -f
Device     Stack  Cluster     F  Nodes
/dev/sdc1  None 
/dev/sdd1  o2cb   webcluster  G  node1, node3, node10
/dev/sdg1  o2cb   webcluster  G  node1, node3, node10
/dev/sdh1  o2cb   webcluster  G  Not mounted
/dev/sdk1  o2cb   webcluster  G  node1, node3, node10
</pre>
 <h2>SEE ALSO</h2>
<p><b>debugfs.ocfs2(8)</b> <b>fsck.ocfs2(8)</b> <b>mkfs.ocfs2(8)</b> <b>mount.ocfs2(8)</b> <b>o2cluster(8)</b> <b><a href="/docs/linux/man/8-o2image/">o2image</a>(8)</b> <b><a href="/docs/linux/man/1-o2info/">o2info</a>(1)</b> <b>tunefs.ocfs2(8)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2004, 2012 Oracle. All rights reserved.</p>
