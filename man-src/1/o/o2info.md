---
title: "o2info(1)"
name: "o2info"
section: "1"
letter: "o"
url: "/docs/linux/man/1-o2info/"
description: "o2info – Show OCFS2 file system information."
---

<p>o2info – Show <i>OCFS2</i> file system information.</p> <h2>SYNOPSIS</h2>
<pre><code>o2info [-C|--cluster-coherent] [--fs-features] [--volinfo] [--mkfs] [--freeinode] [--freefrag chunksize] [--space-usage] [--filestat] &lt;device or file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>o2info</b> shows information about <i>OCFS2</i> file systems. It differs from <b>debugfs.ocfs2(8)</b> in that it allows users with limited read privileges to query similar information. Users do not have to have the read privilege on the device as is expected by <b>debugfs.ocfs2(8)</b>. This utility allows users to provide a path to an object on a mounted file system. The user needs to have the read privilege on that object.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-C, --cluster-coherent</b></dt> 
<dd>Force cluster coherency when querying a mounted file systems. The is disabled by default. Enable this only if accurate information is required as it involves taking cluster locks.  </dd> 
<dt><b>--fs-features</b></dt> 
<dd>Show all the file system features (compat, incompat, ro compat) enabled on the file system.  </dd> 
<dt><b>--volinfo</b></dt> 
<dd>Show file system information such as label, uuid, block and cluster sizes, node slots, etc.  </dd> 
<dt><b>--mkfs</b></dt> 
<dd>Show file system information in <b>mkfs.ocfs2(8)</b> format.  </dd> 
<dt><b>--freeinode</b></dt> 
<dd>Show the inode (allocated/free) count for all slots in the file system.  </dd> 
<dt><b>--freefrag</b> <i>chunksize</i></dt> 
<dd>Show the free space fragmentation of the file system. The chunksize should be equal to or greater than the cluster size.  </dd> 
<dt><b>--space-usage</b></dt> 
<dd>Show the disk space used by a file in block sized units. It also provides the block count of the holes, shared extents and unwritten extents.  </dd> 
<dt><b>--filestat</b></dt> 
<dd>Show the extended <b><a href="/docs/linux/man/1-stat/">stat</a>(1)</b> information that includes the number of clusters consumed by extended attributes, unwritten extents, shared extents and holes, along with the file fragmentation score.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version and exit.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help and exit.  </dd>
</dl> <h2>NOTE</h2>
<p>The utility uses custom info ioctls to query information from a mounted file system. As these info ioctls were added starting in Linux kernel 2.6.37, this utility will not work on mounted <i>OCFS2</i> file systems running on systems having older kernels.</p>
 <h2>EXAMPLES</h2>
<p>Non-privileged users can query the volume information by providing the path to a file on a mounted file system. Priviledged users can provide the path to the device.</p>

<pre># <b>o2info --volinfo /ocfs2/testfile</b>
       Label: webhome
        UUID: 8AB016CD59FC4327A2CDAB69F08518E3
  Block Size: 4096
Cluster Size: 131072
  Node Slots: 8
    Features: backup-super strict-journal-super sparse extended-slotmap 
    Features: inline-data xattr indexed-dirs refcount discontig-bg clusterinfo 
    Features: unwritten</pre><p>The same goes for querying file system fragmentation.</p>

<pre># <b>o2info --freefrag 128 /ocfs2/testfile</b>
Blocksize: 4096 bytes
Clustersize: 131072 bytes
Total clusters: 409599
Free clusters: 376537 (91.92%)
Min. free extent: 256 KB 
Max. free extent: 4091648 KB
Avg. free extent: 172672 KB
Chunksize: 131072 bytes (1 clusters)
Total chunks: 409600
Free chunks: 376537 (91.9%)
HISTOGRAM OF FREE EXTENT SIZES:
Extent Size Range :  Free extents  Free Clusters  Percent
  256K...  512K-  :             4            10    0.00%
  512K... 1024K-  :           251          1179    0.31%
    1M...    2M-  :             5            72    0.02%
    8M...   16M-  :             3           288    0.08%
   32M...   64M-  :             1           447    0.12%
  128M...  256M-  :             2          3371    0.90%
    1G...    2G-  :             1         13823    3.67%
    2G...    4G-  :            12        357347   94.90%</pre> <h2>SEE ALSO</h2>
<p><b>debugfs.ocfs2(8)</b> <b>fsck.ocfs2(8)</b> <b>fsck.ocfs2.checks(8)</b> <b>mkfs.ocfs2(8)</b> <b>mount.ocfs2(8)</b> <b>mounted.ocfs2(8)</b> <b>o2cluster(8)</b> <b><a href="/docs/linux/man/8-o2image/">o2image</a>(8)</b> <b>tunefs.ocfs2(8)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010, 2012 Oracle. All rights reserved.</p>
