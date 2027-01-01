---
title: "ocfs2(7)"
name: "ocfs2"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocfs2/"
description: "OCFS2 – A Shared-Disk Cluster File System for Linux"
---

<p>OCFS2 – A Shared-Disk Cluster File System for Linux</p>
 <h2>INTRODUCTION</h2>
<p><b>OCFS2</b> is a <b>file system</b>. It allows users to store and retrieve data. The data is stored in files that are organized in a hierarchical directory tree. It is a <b>POSIX compliant</b> file system that supports the standard interfaces and the behavioral semantics as spelled out by that specification.</p>
<p>It is also a <b>shared disk cluster</b> file system, one that allows multiple nodes to access the same disk at the same time. This is where the fun begins as allowing a file system to be accessible on multiple nodes opens a can of worms. What if the nodes are of different architectures? What if a node dies while writing to the file system? What data consistency can one expect if processes on two nodes are reading and writing concurrently? What if one node removes a file while it is still being used on another node?</p>
<p>Unlike most shared file systems where the answer is fuzzy, the answer in OCFS2 is very well defined. It behaves on all nodes exactly like a <b>local</b> file system. If a file is removed, the directory entry is removed but the inode is kept as long as it is in use across the cluster. When the last user closes the descriptor, the inode is marked for deletion.</p>
<p>The data consistency model follows the same principle. It works as if the two processes that are running on two different nodes are running on the same node. A read on a node gets the last write irrespective of the IO mode used. The modes can be <i>buffered</i>, <i>direct</i>, <i>asynchronous</i>, <i>splice</i> or <i>memory mapped</i> IOs. It is fully <b>cache coherent</b>.</p>
<p>Take for example the REFLINK feature that allows a user to create multiple write-able snapshots of a file. This feature, like all others, is fully cluster-aware. A file being written to on multiple nodes can be safely reflinked on another. The snapshot created is a point-in-time image of the file that includes both the file data and all its attributes (including extended attributes).</p>
<p>It is a <b>journaling</b> file system. When a node dies, a surviving node transparently replays the journal of the dead node. This ensures that the file system metadata is always consistent. It also defaults to ordered data journaling to ensure the file data is flushed to disk before the journal commit, to remove the small possibility of stale data appearing in files after a crash.</p>
<p>It is <b>architecture</b> and <b>endian neutral</b>. It allows concurrent mounts on nodes with different processors like x86, x86_64, IA64 and PPC64. It handles little and big endian, 32-bit and 64-bit architectures.</p>
<p>It is <b>feature rich</b>. It supports <i>indexed directories</i>, <i>metadata checksums</i>, <i>extended attributes</i>, <i>POSIX ACLs</i>, <i>quotas</i>, <i>REFLINKs</i>, <i>sparse files</i>, <i>unwritten extents</i> and <i>inline-data</i>.</p>
<p>It is <b>fully integrated</b> with the mainline Linux kernel. The file system was merged into Linux kernel 2.6.16 in early 2006.</p>
<p>It is <b>quickly installed</b>. It is available with almost all Linux distributions. The file system is <b>on-disk compatible</b> across all of them.</p>
<p>It is <b>modular</b>. The file system can be configured to operate with other cluster stacks like <i>Pacemaker</i> and <i>CMAN</i> along with its own stack, <i>O2CB</i>.</p>
<p>It is <b>easily configured</b>. The O2CB cluster stack configuration involves editing two files, one for cluster layout and the other for cluster timeouts.</p>
<p>It is <b>very efficient</b>. The file system consumes very little resources. It is used to store virtual machine images in limited memory environments like Xen and KVM.</p>
<p>In summary, OCFS2 is an efficient, easily configured, modular, quickly installed, fully integrated and compatible, feature-rich, architecture and endian neutral, cache coherent, ordered data journaling, POSIX-compliant, shared disk cluster file system.</p>
 <h2>OVERVIEW</h2>
<p>OCFS2 is a general-purpose shared-disk cluster file system for Linux capable of providing both high performance and high availability.</p>
<p>As it provides local file system semantics, it can be used with almost all applications. Cluster-aware applications can make use of cache-coherent parallel I/Os from multiple nodes to scale out applications easily. Other applications can make use of the clustering facilities to fail-over running application in the event of a node failure.</p>
<p>The notable features of the file system are:</p>
<dl> 
<dt><b>Tunable Block size</b></dt> 
<dd>The file system supports block sizes of 512, 1K, 2K and 4K bytes. 4KB is almost always recommended. This feature is available in all releases of the file system.  </dd> 
<dt><b>Tunable Cluster size</b></dt> 
<dd>A cluster size is also referred to as an allocation unit. The file system supports cluster sizes of 4K, 8K, 16K, 32K, 64K, 128K, 256K, 512K and 1M bytes. For most use cases, 4KB is recommended. However, a larger value is recommended for volumes hosting mostly very large files like database files, virtual machine images, etc. A large cluster size allows the file system to store large files more efficiently. This feature is available in all releases of the file system.  </dd> 
<dt><b>Endian and Architecture neutral</b></dt> 
<dd>The file system can be mounted concurrently on nodes having different architectures. Like 32-bit, 64-bit, little-endian (x86, x86_64, ia64) and big-endian (ppc64, s390x). This feature is available in all releases of the file system.  </dd> 
<dt><b>Buffered, Direct, Asynchronous, Splice and Memory Mapped I/O modes</b></dt> 
<dd>The file system supports all modes of I/O for maximum flexibility and performance. It also supports cluster-wide <b>shared writeable <a href="/docs/linux/man/2-mmap/">mmap</a>(2)</b>. The support for bufferred, direct and asynchronous I/O is available in all releases. The support for splice I/O was added in Linux kernel <b>2.6.20</b> and for shared writeable map(2) in <b>2.6.23</b>.  </dd> 
<dt><b>Multiple Cluster Stacks</b></dt> 
<dd>The file system includes a flexible framework to allow it to function with userspace cluster stacks like Pacemaker (<b>pcmk</b>) and CMAN (<b>cman</b>), its own in-kernel cluster stack <b>o2cb</b> and <i>no</i> cluster stack. <p>The support for <b>o2cb</b> cluster stack is available in all releases.</p> <p>The support for <i>no</i> cluster stack, or <b>local</b> mount, was added in Linux kernel <b>2.6.20</b>.</p> <p>The support for userspace cluster stack was added in Linux kernel <b>2.6.26</b>.</p>  </dd> 
<dt><b>Journaling</b></dt> 
<dd>The file system supports both <b>ordered</b> (default) and <b>writeback</b> data journaling modes to provide file system consistency in the event of power failure or system crash. It uses <b>JBD2</b> in Linux kernel <b>2.6.28</b> and later. It used <b>JBD</b> in earlier kernels.  </dd> 
<dt><b>Extent-based Allocations</b></dt> 
<dd>The file system allocates and tracks space in ranges of clusters. This is unlike block based file systems that have to track each and every block. This feature allows the file system to be very efficient when dealing with both large volumes and large files. This feature is available in all releases of the file system.  </dd> 
<dt><b>Sparse files</b></dt> 
<dd>Sparse files are files with holes. With this feature, the file system delays allocating space until a write is issued to a cluster. This feature was added in Linux kernel <b>2.6.22</b> and requires enabling on-disk feature <b>sparse</b>.  </dd> 
<dt><b>Unwritten Extents</b></dt> 
<dd>An unwritten extent is also referred to as user pre-allocation. It allows an application to request a range of clusters to be allocated, but not initialized, within a file. Pre-allocation allows the file system to optimize the data layout with fewer, larger extents. It also provides a performance boost, delaying initialization until the user writes to the clusters. This feature was added in Linux kernel <b>2.6.23</b> and requires enabling on-disk feature <b>unwritten</b>.  </dd> 
<dt><b>Hole Punching</b></dt> 
<dd>Hole punching allows an application to remove arbitrary allocated regions within a file. Creating holes, essentially. This is more efficient than zeroing the same extents. This feature is especially useful in virtualized environments as it allows a block discard in a guest file system to be converted to a hole punch in the host file system thus allowing users to reduce disk space usage. This feature was added in Linux kernel <b>2.6.23</b> and requires enabling on-disk features <b>sparse</b> and <b>unwritten</b>.  </dd> 
<dt><b>Inline-data</b></dt> 
<dd>Inline data is also referred to as data-in-inode as it allows storing small files and directories in the inode block. This not only saves space but also has a positive impact on cold-cache directory and file operations. The data is transparently moved out to an extent when it no longer fits inside the inode block. This feature was added in Linux kernel <b>2.6.24</b> and requires enabling on-disk feature <b>inline-data</b>.  </dd> 
<dt><b>REFLINK</b></dt> 
<dd>REFLINK is also referred to as fast copy. It allows users to atomically (and instantly) copy regular files. In other words, create multiple writeable snapshots of regular files. It is called REFLINK because it looks and feels more like a (hard) <b><a href="/docs/linux/man/2-link/">link</a>(2)</b> than a traditional snapshot. Like a link, it is a regular user operation, subject to the security attributes of the inode being reflinked and not to the super user privileges typically required to create a snapshot. Like a link, it operates within a file system. But unlike a link, it links the inodes at the data extent level allowing each reflinked inode to grow independently as and when written to. Up to four billion inodes can share a data extent. This feature was added in Linux kernel <b>2.6.32</b> and requires enabling on-disk feature <b>refcount</b>.  </dd> 
<dt><b>Allocation Reservation</b></dt> 
<dd>File contiguity plays an important role in file system performance. When a file is fragmented on disk, reading and writing to the file involves many seeks, leading to lower throughput. Contiguous files, on the other hand, minimize seeks, allowing the disks to perform IO at the maximum rate. <p>With allocation reservation, the file system reserves a window in the bitmap for all extending files allowing each to grow as contiguously as possible. As this extra space is not actually allocated, it is available for use by other files if the need arises. This feature was added in Linux kernel <b>2.6.35</b> and can be tuned using the mount option <b>resv_level</b>.</p>  </dd> 
<dt><b>Indexed Directories</b></dt> 
<dd>An indexed directory allows users to perform quick lookups of a file in very large directories. It also results in faster creates and unlinks and thus provides better overall performance. This feature was added in Linux kernel <b>2.6.30</b> and requires enabling on-disk feature <b>indexed-dirs</b>.  </dd> 
<dt><b>File Attributes</b></dt> 
<dd>This refers to EXT2-style file attributes, such as immutable, modified using <b><a href="/docs/linux/man/1-chattr/">chattr</a>(1)</b> and queried using <b><a href="/docs/linux/man/1-lsattr/">lsattr</a>(1)</b>. This feature was added in Linux kernel <b>2.6.19</b>.  </dd> 
<dt><b>Extended Attributes</b></dt> 
<dd>An extended attribute refers to a name:value pair than can be associated with file system objects like regular files, directories, symbolic links, etc. <i>OCFS2</i> allows associating an <i>unlimited</i> number of attributes per object. The attribute names can be up to 255 bytes in length, terminated by the first NUL character. While it is not required, printable names (ASCII) are recommended. The attribute values can be up to 64 KB of arbitrary binary data. These attributes can be modified and listed using standard Linux utilities <b><a href="/docs/linux/man/1-setfattr/">setfattr</a>(1)</b> and <b><a href="/docs/linux/man/1-getfattr/">getfattr</a>(1)</b>. This feature was added in Linux kernel <b>2.6.29</b> and requires enabling on-disk feature <b>xattr</b>.  </dd> 
<dt><b>Metadata Checksums</b></dt> 
<dd>This feature allows the file system to detect silent corruptions in all metadata blocks like inodes and directories. This feature was added in Linux kernel <b>2.6.29</b> and requires enabling on-disk feature <b>metaecc</b>.  </dd> 
<dt><b>POSIX ACLs and Security Attributes</b></dt> 
<dd>POSIX ACLs allows assigning fine-grained discretionary access rights for files and directories. This security scheme is a lot more flexible than the traditional file access permissions that imposes a strict user-group-other model. <p>Security attributes allow the file system to support other security regimes like SELinux, SMACK, AppArmor, etc.</p> <p>Both these security extensions were added in Linux kernel <b>2.6.29</b> and requires enabling on-disk feature <b>xattr</b>.</p>  </dd> 
<dt><b>User and Group Quotas</b></dt> 
<dd>This feature allows setting up usage quotas on user and group basis by using the standard utilities like <b><a href="/docs/linux/man/1-quota/">quota</a>(1)</b>, <b><a href="/docs/linux/man/8-setquota/">setquota</a>(8)</b>, <b><a href="/docs/linux/man/8-quotacheck/">quotacheck</a>(8)</b>, and <b><a href="/docs/linux/man/8-quotaon/">quotaon</a>(8)</b>. This feature was added in Linux kernel <b>2.6.29</b> and requires enabling on-disk features <b>usrquota</b> and <b>grpquota</b>.  </dd> 
<dt><b>Unix File Locking</b></dt> 
<dd>The Unix operating system has historically provided two system calls to lock files. <b><a href="/docs/linux/man/2-flock/">flock</a>(2)</b> or BSD locking and <b><a href="/docs/linux/man/2-fcntl/">fcntl</a>(2)</b> or POSIX locking. <i>OCFS2</i> extends both file locks to the cluster. File locks taken on one node interact with those taken on other nodes. <p>The support for clustered <b><a href="/docs/linux/man/2-flock/">flock</a>(2)</b> was added in Linux kernel <b>2.6.26</b>. All <b><a href="/docs/linux/man/2-flock/">flock</a>(2)</b> options are supported, including the kernels ability to cancel a lock request when an appropriate kill signal is received by the user. This feature is supported with all cluster-stacks including <b>o2cb</b>.</p> <p>The support for clustered <b><a href="/docs/linux/man/2-fcntl/">fcntl</a>(2)</b> was added in Linux kernel <b>2.6.28</b>. But because it requires group communication to make the locks coherent, it is only supported with userspace cluster stacks, <b>pcmk</b> and <b>cman</b> and <i>not</i> with the default cluster stack <b>o2cb</b>.</p>  </dd> 
<dt><b>Comprehensive Tools Support</b></dt> 
<dd>The file system has a comprehensive EXT3-style toolset that tries to use similar parameters for ease-of-use. It includes mkfs.ocfs2(8) (format), tunefs.ocfs2(8) (tune), fsck.ocfs2(8) (check), debugfs.ocfs2(8) (debug), etc.  </dd> 
<dt><b>Online Resize</b></dt> 
<dd>The file system can be dynamically grown using <b>tunefs.ocfs2(8)</b>. This feature was added in Linux kernel <b>2.6.25</b>.  </dd>
</dl> <h2>RECENT CHANGES</h2>
<p>The O2CB cluster stack has a <b>global heartbeat</b> mode. It allows users to specify heartbeat regions that are consistent across all nodes. The cluster stack also allows online addition and removal of both nodes and heartbeat regions.</p>
<p><b>o2cb(8)</b> is the new cluster configuration utility. It is an easy to use utility that allows users to create the cluster configuration on a node that is not part of the cluster. It replaces the older utility <b><a href="/docs/linux/man/8-o2cb_ctl/">o2cb_ctl</a>(8)</b> which has being deprecated.</p>
<p><b><a href="/docs/linux/man/8-ocfs2console/">ocfs2console</a>(8)</b> has been obsoleted.</p>
<p><b>o2info(8)</b> is a new utility that can be used to provide file system information. It allows non-privileged users to see the enabled file system features, block and cluster sizes, extended file stat, free space fragmentation, etc.</p>
<p><b>o2hbmonitor(8)</b> is a <b>o2hb</b> heartbeat monitor. It is an extremely light weight utility that logs messages to the system logger once the heartbeat delay exceeds the warn threshold. This utility is useful in identifying volumes encountering I/O delays.</p>
<p><b>debugfs.ocfs2(8)</b> has some new commands. <i>net_stats</i> shows the <b>o2net</b> message times between various nodes. This is useful in identifying nodes are that slowing down the cluster operations. <i>stat_sysdir</i> allows the user to dump the entire system directory that can be used to debug issues. <i>grpextents</i> dumps the complete free space fragmentation in the cluster group allocator.</p>
<p><b>mkfs.ocfs2(8)</b> now enables <i>xattr</i><b>, </b><i>indexed-dirs</i>, <i>discontig-bg</i>, <i>refcount</i>, <i>extended-slotmap</i> and <i>clusterinfo</i> feature flags by default, in addition to the older defaults, <i>sparse</i>, <i>unwritten</i> and <i>inline-data</i>.</p>
<p><b>mount.ocfs2(8)</b> allows users to specify the level of cache coherency between nodes. By default the file system operates in full coherency mode that also serializes the direct I/Os. While this mode is technically correct, it limits the I/O thruput in a clustered database. This mount option allows the user to limit the cache coherency to only the buffered I/Os to allow multiple nodes to do concurrent direct writes to the same file. This feature works with Linux kernel <b>2.6.37</b> and later.</p>
 <h2>COMPATIBILITY</h2>
<p>The OCFS2 development teams goes to great lengths to maintain compatibility. It attempts to maintain both on-disk and network protocol compatibility across all releases of the file system. It does so even while adding new features that entail on-disk format and network protocol changes. To do this successfully, it follows a few rules:</p>
<p> <br/> <b>1</b>. The on-disk format changes are managed by a set of feature flags that can be turned on and off. The file system in kernel detects these features during mount and continues only if it understands all the features. Users encountering this have the option of either disabling that feature or upgrading the file system to a newer release.</p>
<p><b>2</b>. The latest release of ocfs2-tools is compatible with all versions of the file system. All utilities detect the features enabled on disk and continue only if it understands all the features. Users encountering this have to upgrade the tools to a newer release.</p>
<p><b>3</b>. The network protocol version is negotiated by the nodes to ensure all nodes understand the active protocol version. <br/>
</p>

<dl> 
<dt><b>FEATURE FLAGS</b></dt> 
<dd>The feature flags are split into three categories, namely, <b>Compat</b>, <b>Incompat</b> and <b>RO Compat</b>. <p><b>Compat</b>, or compatible, is a feature that the file system does not need to fully understand to safely read/write to the volume. An example of this is the backup-super feature that added the capability to backup the super block in multiple locations in the file system. As the backup super blocks are typically not read nor written to by the file system, an older file system can safely mount a volume with this feature enabled.</p> <p><b>Incompat</b>, or incompatible, is a feature that the file system needs to fully understand to read/write to the volume. Most features fall under this category.</p> <p><b>RO Compat</b>, or read-only compatible, is a feature that the file system needs to fully understand to write to the volume. Older software can safely read a volume with this feature enabled. An example of this would be user and group quotas. As quotas are manipulated only when the file system is written to, older software can safely mount such volumes in read-only mode.</p> <p>The list of feature flags, the version of the kernel it was added in, the earliest version of the tools that understands it, etc., is as follows:</p>  <table border="1" style="border-style: solid;"> <tr> <td><b>Feature Flags</b></td> <td><b>Kernel Version</b></td> <td><b>Tools Version</b></td> <td><b>Category</b></td> <td><b>Hex Value</b></td> </tr> <tr> <td><i>backup-super</i></td> <td style="text-align: center;">All</td> <td style="text-align: center;">ocfs2-tools 1.2</td> <td style="text-align: center;">Compat</td> <td style="text-align: center;">1</td> </tr> <tr> <td><i>strict-journal-super</i></td> <td style="text-align: center;">All</td> <td style="text-align: center;">All</td> <td style="text-align: center;">Compat</td> <td style="text-align: center;">2</td> </tr> <tr> <td><i>local</i></td> <td style="text-align: center;">Linux 2.6.20</td> <td style="text-align: center;">ocfs2-tools 1.2</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">8</td> </tr> <tr> <td><i>sparse</i></td> <td style="text-align: center;">Linux 2.6.22</td> <td style="text-align: center;">ocfs2-tools 1.4</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">10</td> </tr> <tr> <td><i>inline-data</i></td> <td style="text-align: center;">Linux 2.6.24</td> <td style="text-align: center;">ocfs2-tools 1.4</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">40</td> </tr> <tr> <td><i>extended-slotmap</i></td> <td style="text-align: center;">Linux 2.6.27</td> <td style="text-align: center;">ocfs2-tools 1.6</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">100</td> </tr> <tr> <td><i>xattr</i></td> <td style="text-align: center;">Linux 2.6.29</td> <td style="text-align: center;">ocfs2-tools 1.6</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">200</td> </tr> <tr> <td><i>indexed-dirs</i></td> <td style="text-align: center;">Linux 2.6.30</td> <td style="text-align: center;">ocfs2-tools 1.6</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">400</td> </tr> <tr> <td><i>metaecc</i></td> <td style="text-align: center;">Linux 2.6.29</td> <td style="text-align: center;">ocfs2-tools 1.6</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">800</td> </tr> <tr> <td><i>refcount</i></td> <td style="text-align: center;">Linux 2.6.32</td> <td style="text-align: center;">ocfs2-tools 1.6</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">1000</td> </tr> <tr> <td><i>discontig-bg</i></td> <td style="text-align: center;">Linux 2.6.35</td> <td style="text-align: center;">ocfs2-tools 1.6</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">2000</td> </tr> <tr> <td><i>clusterinfo</i></td> <td style="text-align: center;">Linux 2.6.37</td> <td style="text-align: center;">ocfs2-tools 1.8</td> <td style="text-align: center;">Incompat</td> <td style="text-align: center;">4000</td> </tr> <tr> <td><i>unwritten</i></td> <td style="text-align: center;">Linux 2.6.23</td> <td style="text-align: center;">ocfs2-tools 1.4</td> <td style="text-align: center;">RO Compat</td> <td style="text-align: center;">1</td> </tr> <tr> <td><i>grpquota</i></td> <td style="text-align: center;">Linux 2.6.29</td> <td style="text-align: center;">ocfs2-tools 1.6</td> <td style="text-align: center;">RO Compat</td> <td style="text-align: center;">2</td> </tr> <tr> <td><i>usrquota</i></td> <td style="text-align: center;">Linux 2.6.29</td> <td style="text-align: center;">ocfs2-tools 1.6</td> <td style="text-align: center;">RO Compat</td> <td style="text-align: center;">4</td> </tr> </table> <p>To query the features enabled on a volume, do:</p>  <pre>$ o2info --fs-features /dev/sdf1
backup-super strict-journal-super sparse extended-slotmap inline-data xattr
indexed-dirs refcount discontig-bg clusterinfo unwritten
    </pre>  </dd> 
<dt><b>ENABLING AND DISABLING FEATURES</b></dt> 
<dd> <p>The format utility, <b>mkfs.ocfs2(8)</b>, allows a user to enable and disable specific features using the fs-features option. The features are provided as a comma separated list. The enabled features are listed as is. The disabled features are prefixed with <b>no</b>. The example below shows the file system being formatted with sparse disabled and inline-data enabled.</p>  <pre># mkfs.ocfs2 --fs-features=nosparse,inline-data /dev/sda1
    </pre> <p>After formatting, the users can toggle features using the tune utility, <b>tunefs.ocfs2(8)</b>. This is an <i>offline</i> operation. The volume needs to be umounted across the cluster. The example below shows the sparse feature being enabled and inline-data disabled.</p>  <pre># tunefs.ocfs2 --fs-features=sparse,noinline-data /dev/sda1
    </pre> <p>Care should be taken before enabling and disabling features. Users planning to use a volume with an older version of the file system will be better of not enabling newer features as turning disabling may not succeed.</p> <p>An example would be disabling the sparse feature; this requires filling every hole. The operation can only succeed if the file system has enough free space.</p>  </dd> 
<dt><b>DETECTING FEATURE INCOMPATIBILITY</b></dt> 
<dd> <p>Say one tries to mount a volume with an incompatible feature. What happens then? How does one detect the problem? How does one know the name of that incompatible feature?</p> <p>To begin with, one should look for error messages in <b>dmesg(8)</b>. Mount failures that are due to an incompatible feature will always result in an error message like the following:</p>  <pre>ERROR: couldn't mount because of unsupported optional features (200).
    </pre> <p>Here the file system is unable to mount the volume due to an unsupported optional feature. That means that that feature is an <b>Incompat</b> feature. By referring to the table above, one can then deduce that the user failed to mount a volume with the <b>xattr</b> feature enabled. (The value in the error message is in hexadecimal.)</p> <p>Another example of an error message due to incompatibility is as follows:</p>  <pre>ERROR: couldn't mount RDWR because of unsupported optional features (1).
    </pre> <p>Here the file system is unable to mount the volume in the RW mode. That means that that feature is a <b>RO Compat</b> feature. Another look at the table and it becomes apparent that the volume had the <b>unwritten</b> feature enabled.</p> <p>In both cases, the user has the option of disabling the feature. In the second case, the user has the choice of mounting the volume in the RO mode.</p>  </dd>
</dl> <h2>GETTING STARTED</h2>
<p>The OCFS2 software is split into two components, namely, kernel and tools. The kernel component includes the core file system and the cluster stack, and is packaged along with the kernel. The tools component is packaged as <b>ocfs2-tools</b> and needs to be specifically installed. It provides utilities to format, tune, mount, debug and check the file system.</p>
<p>To install <b>ocfs2-tools</b>, refer to the package handling utility in in your distributions.</p>
<p>The next step is selecting a cluster stack. The options include:</p>
<p> <br/> <b>A</b>. No cluster stack, or <b>local mount</b>.</p>
<p><b>B</b>. In-kernel <b>o2cb</b> cluster stack with <b>local</b> or <b>global</b> heartbeat.</p>
<p><b>C</b>. Userspace cluster stacks <b>pcmk</b> or <b>cman</b>. <br/>
</p>
<p>The file system allows changing cluster stacks easily using <b>tunefs.ocfs2(8)</b>. To list the cluster stacks stamped on the OCFS2 volumes, do:</p>

<pre># mounted.ocfs2 -d
Device     Stack  Cluster     F  UUID                              Label
/dev/sdb1  o2cb   webcluster  G  DCDA2845177F4D59A0F2DCD8DE507CC3  hbvol1
/dev/sdc1  None                  23878C320CF3478095D1318CB5C99EED  localmount
/dev/sdd1  o2cb   webcluster  G  8AB016CD59FC4327A2CDAB69F08518E3  webvol
/dev/sdg1  o2cb   webcluster  G  77D95EF51C0149D2823674FCC162CF8B  logsvol
/dev/sdh1  o2cb   webcluster  G  BBA1DBD0F73F449384CE75197D9B7098  scratch
</pre>

<dl> 
<dt><b>NON-CLUSTERED OR LOCAL MOUNT</b></dt> 
<dd> <p>To format a <i>OCFS2</i> volume as a non-clustered (<b>local</b>) volume, do:</p>  <pre># mkfs.ocfs2 -L &quot;mylabel&quot; --fs-features=local /dev/sda1
    </pre> <p>To convert an existing clustered volume to a non-clustered volume, do:</p>  <pre># tunefs.ocfs2 --fs-features=local /dev/sda1
    </pre> <p>Non-clustered volumes do not interact with the cluster stack. One can have both clustered and non-clustered volumes mounted at the same time.</p> <p>While formatting a non-clustered volume, users should consider the possibility of later converting that volume to a clustered one. If there is a possibility of that, then the user should add enough node-slots using the -N option. Adding node-slots during format creates journals with large extents. If created later, then the journals will be fragmented which is not good for performance.</p>  </dd> 
<dt><b>CLUSTERED MOUNT WITH O2CB CLUSTER STACK</b></dt> 
<dd> <p>Only one of the two heartbeat mode can be active at any one time. Changing heartbeat modes is an offline operation.</p> <p>Both heartbeat modes require /etc/ocfs2/cluster.conf and /etc/sysconfig/o2cb to be populated as described in <b>ocfs2.cluster.conf(5)</b> and <b>o2cb.sysconfig(5)</b> respectively. The only difference in set up between the two modes is that <b>global</b> requires heartbeat devices to be configured whereas <b>local</b> does not.</p> <p>Refer <b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b> for more information.</p>  </dd>
</dl> <dl> 
<dt><b>LOCAL HEARTBEAT</b></dt> 
<dd>This is the default heartbeat mode. The user needs to populate the configuration files as described in <b>ocfs2.cluster.conf(5)</b> and <b>o2cb.sysconfig(5)</b>. In this mode, the cluster stack heartbeats on all mounted volumes. Thus, one does not have to specify heartbeat devices in cluster.conf. <p>Once configured, the <b>o2cb</b> cluster stack can be onlined and offlined as follows:</p>  <pre># service o2cb online
Setting cluster stack &quot;o2cb&quot;: OK
Registering O2CB cluster &quot;webcluster&quot;: OK
Setting O2CB cluster timeouts : OK
# service o2cb offline
Clean userdlm domains: OK
Stopping O2CB cluster webcluster: OK
Unregistering O2CB cluster &quot;webcluster&quot;: OK
    </pre>  </dd> 
<dt><b>GLOBAL HEARTBEAT</b></dt> 
<dd>The configuration is similar to <b>local</b> heartbeat. The one additional step in this mode is that it requires heartbeat devices to be also configured. <p>These heartbeat devices are OCFS2 formatted volumes with global heartbeat enabled on disk. These volumes can later be mounted and used as clustered file systems.</p> <p>The steps to format a volume with global heartbeat enabled is listed in <b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b>. Also listed there is listing all volumes with the cluster stack stamped on disk.</p> <p>In this mode, the heartbeat is started when the cluster is onlined and stopped when the cluster is offlined.</p>  <pre># service o2cb online
Setting cluster stack &quot;o2cb&quot;: OK
Registering O2CB cluster &quot;webcluster&quot;: OK
Setting O2CB cluster timeouts : OK
Starting global heartbeat for cluster &quot;webcluster&quot;: OK
# service o2cb offline
Clean userdlm domains: OK
Stopping global heartbeat on cluster &quot;webcluster&quot;: OK
Stopping O2CB cluster webcluster: OK
Unregistering O2CB cluster &quot;webcluster&quot;: OK
# service o2cb status
Driver for &quot;configfs&quot;: Loaded
Filesystem &quot;configfs&quot;: Mounted
Stack glue driver: Loaded
Stack plugin &quot;o2cb&quot;: Loaded
Driver for &quot;ocfs2_dlmfs&quot;: Loaded
Filesystem &quot;ocfs2_dlmfs&quot;: Mounted
Checking O2CB cluster &quot;webcluster&quot;: Online
  Heartbeat dead threshold: 31
  Network idle timeout: 30000
  Network keepalive delay: 2000
  Network reconnect delay: 2000
  Heartbeat mode: Global
Checking O2CB heartbeat: Active
  77D95EF51C0149D2823674FCC162CF8B /dev/sdg1
Nodes in O2CB cluster: 92 96
    </pre>  </dd>
</dl> 
<dl> 
<dt><b>CLUSTERED MOUNT WITH USERSPACE CLUSTER STACK</b></dt> 
<dd> <p>Configure and online the userspace stack <b>pcmk</b> or <b>cman</b> before using <b>tunefs.ocfs2(8)</b> to update the cluster stack on disk.</p>  <pre># tunefs.ocfs2 --update-cluster-stack /dev/sdd1
Updating on-disk cluster information to match the running cluster.
DANGER: YOU MUST BE ABSOLUTELY SURE THAT NO OTHER NODE IS USING THIS
FILESYSTEM BEFORE MODIFYING ITS CLUSTER CONFIGURATION.
Update the on-disk cluster information? y
    </pre> <p>Refer to the cluster stack documentation for information on starting and stopping the cluster stack.</p>  </dd>
</dl> <h2>FILE SYSTEM UTILITIES</h2>
<p>This sections lists the utilities that are used to manage the <i>OCFS2</i> file systems. This includes tools to format, tune, check, mount, debug the file system. Each utility has a man page that lists its capabilities in detail.</p>

<dl> 
<dt><b>mkfs.ocfs2(8)</b></dt> 
<dd>This is the file system <i>format</i> utility. All volumes have to be formatted prior to its use. As this utility overwrites the volume, use it with care. Double check to ensure the volume is not in use on any node in the cluster. <p>As a precaution, the utility will abort if the volume is locally mounted. It also detects use across the cluster if used by OCFS2. But these checks are not comprehensive and can be overridden. So use it with care.</p> <p>While it is not always required, the cluster should be online.</p>  </dd> 
<dt><b>tunefs.ocfs2(8)</b></dt> 
<dd>This is the file system <i>tune</i> utility. It allows users to change certain on-disk parameters like label, uuid, number of node-slots, volume size and the size of the journals. It also allows turning on and off the file system features as listed above. <p>This utility requires the cluster to be online.</p>  </dd> 
<dt><b>fsck.ocfs2(8)</b></dt> 
<dd>This is the file system <i>check</i> utility. It detects and fixes on-disk errors. All the check codes and their fixes are listed in <b>fsck.ocfs2.checks(8)</b>. <p>This utility requires the cluster to be online to ensure the volume is not in use on another node and to prevent the volume from being mounted for the duration of the check.</p>  </dd> 
<dt><b>mount.ocfs2(8)</b></dt> 
<dd>This is the file system <i>mount</i> utility. It is invoked indirectly by the <b><a href="/docs/linux/man/8-mount/">mount</a>(8)</b> utility. <p>This utility detects the cluster status and aborts if the cluster is offline or does not match the cluster stamped on disk.</p>  </dd> 
<dt><b>o2cluster(8)</b></dt> 
<dd>This is the file system <i>cluster stack update</i> utility. It allows the users to update the on-disk cluster stack to the one provided. <p>This utility only updates the disk if the utility is reasonably assured that the file system is not in use on any node.</p>  </dd> 
<dt><b><a href="/docs/linux/man/1-o2info/">o2info</a>(1)</b></dt> 
<dd>This is the file system <i>information</i> utility. It provides information like the features enabled on disk, block size, cluster size, free space fragmentation, etc. <p>It can be used by both privileged and non-privileged users. Users having read permission on the device can provide the path to the device. Other users can provide the path to a file on a mounted file system.</p>  </dd> 
<dt><b>debugfs.ocfs2(8)</b></dt> 
<dd>This is the file system <i>debug</i> utility. It allows users to examine all file system structures including walking directory structures, displaying inodes, backing up files, etc., without mounting the file system. <p>This utility requires the user to have read permission on the device.</p>  </dd> 
<dt><b><a href="/docs/linux/man/8-o2image/">o2image</a>(8)</b></dt> 
<dd>This is the file system <i>image</i> utility. It allows users to copy the file system metadata skeleton, including the inodes, directories, bitmaps, etc. As it excludes data, it shrinks the size of the file system tremendously. <p>The image file created can be used in debugging on-disk corruptions.</p>  </dd> 
<dt><b>mounted.ocfs2(8)</b></dt> 
<dd>This is the file system <i>detect</i> utility. It detects all <i>OCFS2</i> volumes in the system and lists its label, uuid and cluster stack.  </dd>
</dl> <h2>O2CB CLUSTER STACK UTILITIES</h2>
<p>This sections lists the utilities that are used to manage <i>O2CB</i> cluster stack. Each utility has a man page that lists its capabilities in detail.</p>
<dl> 
<dt><b>o2cb(8)</b></dt> 
<dd>This is the cluster <i>configuration</i> utility. It allows users to update the cluster configuration by adding and removing nodes and heartbeat regions. This utility is used by the <i>o2cb</i> init script to online and offline the cluster. <p>This is a <b>new</b> utility and replaces <b><a href="/docs/linux/man/8-o2cb_ctl/">o2cb_ctl</a>(8)</b> which has been deprecated.</p>  </dd> 
<dt><b><a href="/docs/linux/man/8-ocfs2_hb_ctl/">ocfs2_hb_ctl</a>(8)</b></dt> 
<dd>This is the cluster heartbeat utility. It allows users to start and stop <b>local</b> heartbeat. This utility is invoked by <b>mount.ocfs2(8)</b> and should not be invoked directly by the user.  </dd> 
<dt><b>o2hbmonitor(8)</b></dt> 
<dd>This is the disk heartbeat monitor. It tracks the elapsed time since the last heartbeat and logs warnings once that time exceeds the warn threshold.  </dd>
</dl> <h2>FILE SYSTEM NOTES</h2>
<p>This section includes some useful notes that may prove helpful to the user.</p>
<dl> 
<dt><b>BALANCED CLUSTER</b></dt> 
<dd>A cluster is a computer. This is a fact and not a slogan. What this means is that an errant node in the cluster can affect the behavior of other nodes. If one node is slow, the cluster operations will slow down on all nodes. To prevent that, it is best to have a balanced cluster. This is a cluster that has equally powered and loaded nodes. <p>The standard recommendation for such clusters is to have identical hardware and software across all the nodes. However, that is not a hard and fast rule. After all, we have taken the effort to ensure that OCFS2 works in a mixed architecture environment.</p> <p>If one uses OCFS2 in a mixed architecture environment, try to ensure that the nodes are equally powered and loaded. The use of a load balancer can assist with the latter. Power refers to the number of processors, speed, amount of memory, I/O throughput, network bandwidth, etc. In reality, having equally powered heterogeneous nodes is not always practical. In that case, make the lower node numbers more powerful than the higher node numbers. The O2CB cluster stack favors lower node numbers in all of its tiebreaking logic.</p> <p>This is not to suggest you should add a single core node in a cluster of quad cores. No amount of node number juggling will help you there.</p>  </dd> 
<dt><b>FILE DELETION</b></dt> 
<dd>In Linux, <a href="/docs/linux/man/1-rm/">rm</a>(1) removes the directory entry. It does not necessarily delete the corresponding inode. But by removing the directory entry, it gives the illusion that the inode has been deleted. This puzzles users when they do not see a corresponding up-tick in the reported free space. The reason is that inode deletion has a few more hurdles to cross. <p>First is the hard link count, that indicates the number of directory entries pointing to that inode. As long as an inode has one or more directory entries pointing to it, it cannot be deleted. The file system has to wait for the removal of all those directory entries. In other words, wait for that count to drop to zero.</p> <p>The second hurdle is the POSIX semantics allowing files to be unlinked even while they are in-use. In OCFS2, that translates to in-use across the cluster. The file system has to wait for all processes across the cluster to stop using the inode.</p> <p>Once these conditions are met, the inode is deleted and the freed space is visible after the next sync.</p> <p>Now the amount of space freed depends on the allocation. Only space that is actually allocated to that inode is freed. The example below shows a sparsely allocated file of size 51TB of which only 2.4GB is actually allocated.</p>  <pre>$ ls -lsh largefile 
2.4G -rw-r--r-- 1 mark mark 51T Sep 29 15:04 largefile
    </pre> <p>Furthermore, for reflinked files, only private extents are freed. Shared extents are freed when the last inode accessing it, is deleted. The example below shows a 4GB file that shares 3GB with other reflinked files. Deleting it will increase the free space by 1GB. However, if it is the only remaining file accessing the shared extents, the full 4G will be freed. (More information on the shared-du(1) utility is provided below.)</p>  <pre>$ shared-du -m -c --shared-size reflinkedfile
4000    (3000)  reflinkedfile
    </pre> <p>The deletion itself is a multi-step process. Once the hard link count falls to zero, the inode is moved to the orphan_dir system directory where it remains until the last process, across the cluster, stops using the inode. Then the file system frees the extents and adds the freed space count to the truncate_log system file where it remains until the next sync. The freed space is made visible to the user only after that sync.</p>  </dd> 
<dt><b>DIRECTORY LISTING</b></dt> 
<dd><a href="/docs/linux/man/1-ls/">ls</a>(1) may be a simple command, but it is not cheap. What is expensive is not the part where it reads the directory listing, but the second part where it reads all the inodes, also referred as an inode <a href="/docs/linux/man/2-stat/">stat</a>(2). If the inodes are not in cache, this can entail disk I/O. Now, while a cold cache inode <a href="/docs/linux/man/2-stat/">stat</a>(2) is expensive in all file systems, it is especially so in a clustered file system as it needs to take a cluster lock on each inode. <p>A hot cache <a href="/docs/linux/man/2-stat/">stat</a>(2), on the other hand, has shown to perform on OCFS2 like it does on EXT3.</p> <p>In other words, the second <a href="/docs/linux/man/1-ls/">ls</a>(1) will be quicker than the first. However, it is not guaranteed. Say you have a million files in a file system and not enough kernel memory to cache all the inodes. In that case, each <a href="/docs/linux/man/1-ls/">ls</a>(1) will involve some cold cache <a href="/docs/linux/man/2-stat/">stat</a>(2)s.</p>  </dd> 
<dt><b>ALLOCATION RESERVATION</b></dt> 
<dd>Allocation reservation allows multiple concurrently extending files to grow as contiguously as possible. One way to demonstrate its functioning is to run a script that extends multiple files in a circular order. The script below does that by writing one hundred 4KB chunks to four files, one after another.  <pre>$ for i in $(seq 0 99);
&gt; do
&gt;   for j in $(seq 4);
&gt;   do
&gt;     dd if=/dev/zero of=file$j bs=4K count=1 seek=$i;
&gt;   done;
&gt; done;
    </pre> <p>When run on a system running Linux kernel 2.6.34 or earlier, we end up with files with 100 extents each. That is full fragmentation. As the files are being extended one after another, the on-disk allocations are fully interleaved.</p>  <pre>$ filefrag file1 file2 file3 file4
file1: 100 extents found
file2: 100 extents found
file3: 100 extents found
file4: 100 extents found
    </pre> <p>When run on a system running Linux kernel 2.6.35 or later, we see files with 7 extents each. That is a lot fewer than before. Fewer extents mean more on-disk contiguity and that always leads to better overall performance.</p>  <pre>$ filefrag file1 file2 file3 file4
file1: 7 extents found
file2: 7 extents found
file3: 7 extents found
file4: 7 extents found
    </pre>  </dd> 
<dt><b>REFLINK OPERATION</b></dt> 
<dd>This feature allows a user to create a writeable snapshot of a regular file. In this operation, the file system creates a new inode with the same extent pointers as the original inode. Multiple inodes are thus able to share data extents. This adds a twist in file system administration because none of the existing file system utilities in Linux expect this behavior. <a href="/docs/linux/man/1-du/">du</a>(1), a utility to used to compute file space usage, simply adds the blocks allocated to each inode. As it does not know about shared extents, it over estimates the space used. Say, we have a 5GB file in a volume having 42GB free.  <pre>$ ls -l
total 5120000
-rw-r--r--  1 jeff jeff   5242880000 Sep 24 17:15 myfile
$ du -m myfile*
5000    myfile
$ df -h .
Filesystem            Size  Used Avail Use% Mounted on
/dev/sdd1             50G   8.2G   42G  17% /ocfs2
    </pre> <p>If we were to reflink it 4 times, we would expect the directory listing to report five 5GB files, but the <a href="/docs/linux/man/1-df/">df</a>(1) to report no loss of available space. <a href="/docs/linux/man/1-du/">du</a>(1), on the other hand, would report the disk usage to climb to 25GB.</p>  <pre>$ reflink myfile myfile-ref1
$ reflink myfile myfile-ref2
$ reflink myfile myfile-ref3
$ reflink myfile myfile-ref4
$ ls -l
total 25600000
-rw-r--r--  1 jeff jeff   5242880000 Sep 24 17:15 myfile
-rw-r--r--  1 jeff jeff   5242880000 Sep 24 17:16 myfile-ref1
-rw-r--r--  1 jeff jeff   5242880000 Sep 24 17:16 myfile-ref2
-rw-r--r--  1 jeff jeff   5242880000 Sep 24 17:16 myfile-ref3
-rw-r--r--  1 jeff jeff   5242880000 Sep 24 17:16 myfile-ref4
$ df -h .
Filesystem            Size  Used Avail Use% Mounted on
/dev/sdd1             50G   8.2G   42G  17% /ocfs2
$ du -m myfile*
5000    myfile
5000    myfile-ref1
5000    myfile-ref2
5000    myfile-ref3
5000    myfile-ref4
25000 total
    </pre> <p>Enter <b>shared-du(1)</b>, a shared extent-aware du. This utility reports the shared extents per file in parenthesis and the overall footprint. As expected, it lists the overall footprint at 5GB. One can view the details of the extents using <b>shared-filefrag(1)</b>. Both these utilities are available at http://oss.oracle.com/~smushran/reflink-tools/. We are currently in the process of pushing the changes to the upstream maintainers of these utilities.</p>  <pre>$ shared-du -m -c --shared-size myfile*
5000    (5000)  myfile
5000    (5000)  myfile-ref1
5000    (5000)  myfile-ref2
5000    (5000)  myfile-ref3
5000    (5000)  myfile-ref4
25000 total
5000 footprint
# shared-filefrag -v myfile
Filesystem type is: 7461636f
File size of myfile is 5242880000 (1280000 blocks, blocksize 4096)
ext logical physical expected length flags
0         0  2247937            8448
1      8448  2257921  2256384  30720
2     39168  2290177  2288640  30720
3     69888  2322433  2320896  30720
4    100608  2354689  2353152  30720
7    192768  2451457  2449920  30720
 . . .
37  1073408  2032129  2030592  30720 shared
38  1104128  2064385  2062848  30720 shared
39  1134848  2096641  2095104  30720 shared
40  1165568  2128897  2127360  30720 shared
41  1196288  2161153  2159616  30720 shared
42  1227008  2193409  2191872  30720 shared
43  1257728  2225665  2224128  22272 shared,eof
myfile: 44 extents found
    </pre>  </dd> 
<dt><b>DATA COHERENCY</b></dt> 
<dd>One of the challenges in a shared file system is data coherency when multiple nodes are writing to the same set of files. NFS, for example, provides close-to-open data coherency that results in the data being flushed to the server when the file is closed on the client. This leaves open a wide window for stale data being read on another node. <p>A simple test to check the data coherency of a shared file system involves concurrently appending the same file. Like running &quot;uname -a &gt;&gt;/dir/file&quot; using a parallel distributed shell like dsh or pconsole. If coherent, the file will contain the results from all nodes.</p>  <pre># dsh -R ssh -w node32,node33,node34,node35 &quot;uname -a &gt;&gt; /ocfs2/test&quot;
# cat /ocfs2/test
Linux node32 2.6.32-10 #1 SMP Fri Sep 17 17:51:41 EDT 2010 x86_64 x86_64 x86_64 GNU/Linux
Linux node35 2.6.32-10 #1 SMP Fri Sep 17 17:51:41 EDT 2010 x86_64 x86_64 x86_64 GNU/Linux
Linux node33 2.6.32-10 #1 SMP Fri Sep 17 17:51:41 EDT 2010 x86_64 x86_64 x86_64 GNU/Linux
Linux node34 2.6.32-10 #1 SMP Fri Sep 17 17:51:41 EDT 2010 x86_64 x86_64 x86_64 GNU/Linux
    </pre> <p>OCFS2 is a <b>fully cache coherent</b> cluster file system.</p>  </dd> 
<dt><b>DISCONTIGUOUS BLOCK GROUP</b></dt> 
<dd>Most file systems pre-allocate space for inodes during format. OCFS2 dynamically allocates this space when required. <p>However, this dynamic allocation has been problematic when the free space is very fragmented, because the file system required the inode and extent allocators to grow in contiguous fixed-size chunks.</p> <p>The discontiguous block group feature takes care of this problem by allowing the allocators to grow in smaller, variable-sized chunks.</p> <p>This feature was added in Linux kernel <b>2.6.35</b> and requires enabling on-disk feature <b>discontig-bg</b>.</p>  </dd> 
<dt><b>BACKUP SUPER BLOCKS</b></dt> 
<dd>A file system super block stores critical information that is hard to recreate. In OCFS2, it stores the block size, cluster size, and the locations of the root and system directories, among other things. As this block is close to the start of the disk, it is very susceptible to being overwritten by an errant write. Say, dd if=file of=/dev/sda1. <p>Backup super blocks are copies of the super block. These blocks are dispersed in the volume to minimize the chances of being overwritten. On the small chance that the original gets corrupted, the backups are available to scan and fix the corruption.</p> <p><b>mkfs.ocfs2(8)</b> enables this feature by default. Users can disable this by specifying <b>--fs-features=nobackup-super</b> during format.</p> <p><b><a href="/docs/linux/man/1-o2info/">o2info</a>(1)</b> can be used to view whether the feature has been enabled on a device.</p>  <pre># o2info --fs-features /dev/sdb1
backup-super strict-journal-super sparse extended-slotmap inline-data xattr
indexed-dirs refcount discontig-bg clusterinfo unwritten
    </pre> <p>In OCFS2, the super block is on the third block. The backups are located at the <b>1G,</b> <b>4G, 16G, 64G, 256G and 1T</b><b> byte offsets. The actual number of backup blocks depends</b> <b>on the size of the device. The super block is not backed up on devices smaller than 1GB.</b></p> <p><b>fsck.ocfs2(8)</b> refers to these six offsets by numbers, 1 to 6. Users can specify any backup with the -r option to recover the volume. The example below uses the second backup. If successful, <b>fsck.ocfs2(8)</b> overwrites the corrupted super block with the backup.</p>  <pre># fsck.ocfs2 -f -r 2 /dev/sdb1
fsck.ocfs2 1.8.0
[RECOVER_BACKUP_SUPERBLOCK] Recover superblock information from backup block#1048576? &lt;n&gt; y
Checking OCFS2 filesystem in /dev/sdb1:
  Label:              webhome
  UUID:               B3E021A2A12B4D0EB08E9E986CDC7947
  Number of blocks:   13107196
  Block size:         4096
  Number of clusters: 13107196
  Cluster size:       4096
  Number of slots:    8
/dev/sdb1 was run with -f, check forced.
Pass 0a: Checking cluster allocation chains
Pass 0b: Checking inode allocation chains
Pass 0c: Checking extent block allocation chains
Pass 1: Checking inodes and blocks.
Pass 2: Checking directory entries.
Pass 3: Checking directory connectivity.
Pass 4a: checking for orphaned inodes
Pass 4b: Checking inodes link counts.
All passes succeeded.
    </pre>  </dd> 
<dt><b>SYNTHETIC FILE SYSTEMS</b></dt> 
<dd>The OCFS2 development effort included two synthetic file systems, configfs and dlmfs. It also makes use of a third, debugfs.  </dd>
</dl> <dl> 
<dt><b>configfs</b></dt> 
<dd>configfs has since been accepted as a generic kernel component and is also used by netconsole and fs/dlm. OCFS2 tools use it to communicate the list of nodes in the cluster, details of the heartbeat device, cluster timeouts, and so on to the in-kernel node manager. The o2cb init script mounts this file system at /sys/kernel/config.  </dd> 
<dt><b>dlmfs</b></dt> 
<dd>dlmfs exposes the in-kernel o2dlm to the user-space. While it was developed primarily for OCFS2 tools, it has seen usage by others looking to add a cluster locking dimension in their applications. Users interested in doing the same should look at the libo2dlm library provided by ocfs2-tools. The o2cb init script mounts this file system at /dlm.  </dd> 
<dt><b>debugfs</b></dt> 
<dd>OCFS2 uses debugfs to expose its in-kernel information to user space. For example, listing the file system cluster locks, dlm locks, dlm state, o2net state, etc. Users can access the information by mounting the file system at /sys/kernel/debug. To automount, add the following to /etc/fstab: debugfs /sys/kernel/debug debugfs defaults 0 0</dd>
</dl> 
<dl> 
<dt><b>DISTRIBUTED LOCK MANAGER</b></dt> 
<dd>One of the key technologies in a cluster is the lock manager, which maintains the locking state of all resources across the cluster. An easy implementation of a lock manager involves designating one node to handle everything. In this model, if a node wanted to acquire a lock, it would send the request to the lock manager. However, this model has a weakness: lock manager’s death causes the cluster to seize up. <p>A better model is one where all nodes manage a subset of the lock resources. Each node maintains enough information for all the lock resources it is interested in. On event of a node death, the remaining nodes pool in the information to reconstruct the lock state maintained by the dead node. In this scheme, the locking overhead is distributed amongst all the nodes. Hence, the term distributed lock manager.</p> <p>O2DLM is a distributed lock manager. It is based on the specification titled &quot;Programming Locking Application&quot; written by Kristin Thomas and is available at the following link. http://opendlm.sourceforge.net/cvsmirror/opendlm/docs/dlmbook_final.pdf</p>  </dd> 
<dt><b>DLM DEBUGGING</b></dt> 
<dd>O2DLM has a rich debugging infrastructure that allows it to show the state of the lock manager, all the lock resources, among other things. The figure below shows the dlm state of a nine-node cluster that has just lost three nodes: 12, 32, and 35. It can be ascertained that node 7, the recovery master, is currently recovering node 12 and has received the lock states of the dead node from all other live nodes.  <pre># cat /sys/kernel/debug/o2dlm/45F81E3B6F2B48CCAAD1AE7945AB2001/dlm_state
Domain: 45F81E3B6F2B48CCAAD1AE7945AB2001  Key: 0x10748e61
Thread Pid: 24542  Node: 7  State: JOINED
Number of Joins: 1  Joining Node: 255
Domain Map: 7 31 33 34 40 50
Live Map: 7 31 33 34 40 50
Lock Resources: 48850 (439879)
MLEs: 0 (1428625)
  Blocking: 0 (1066000)
  Mastery: 0 (362625)
  Migration: 0 (0)
Lists: Dirty=Empty  Purge=Empty  PendingASTs=Empty  PendingBASTs=Empty
Purge Count: 0  Refs: 1
Dead Node: 12
Recovery Pid: 24543  Master: 7  State: ACTIVE
Recovery Map: 12 32 35
Recovery Node State:
        7 - DONE
        31 - DONE
        33 - DONE
        34 - DONE
        40 - DONE
        50 - DONE
    </pre> <p>The figure below shows the state of a dlm lock resource that is mastered (owned) by node 25, with 6 locks in the granted queue and node 26 holding the EX (writelock) lock on that resource.</p>  <pre># debugfs.ocfs2 -R &quot;dlm_locks M000000000000000022d63c00000000&quot; /dev/sda1
Lockres: M000000000000000022d63c00000000   Owner: 25    State: 0x0
Last Used: 0      ASTs Reserved: 0    Inflight: 0    Migration Pending: No
Refs: 8    Locks: 6    On Lists: None
Reference Map: 26 27 28 94 95
 Lock-Queue  Node  Level  Conv  Cookie           Refs  AST  BAST  Pending-Action
 Granted     94    NL     -1    94:3169409       2     No   No    None
 Granted     28    NL     -1    28:3213591       2     No   No    None
 Granted     27    NL     -1    27:3216832       2     No   No    None
 Granted     95    NL     -1    95:3178429       2     No   No    None
 Granted     25    NL     -1    25:3513994       2     No   No    None
 Granted     26    EX     -1    26:3512906       2     No   No    None
    </pre> <p>The figure below shows a lock from the file system perspective. Specifically, it shows a lock that is in the process of being upconverted from a NL to EX. Locks in this state are are referred to in the file system as busy locks and can be listed using the debugfs.ocfs2 command, &quot;fs_locks -B&quot;.</p>  <pre># debugfs.ocfs2 -R &quot;fs_locks -B&quot; /dev/sda1
Lockres: M000000000000000000000b9aba12ec  Mode: No Lock
Flags: Initialized Attached Busy
RO Holders: 0  EX Holders: 0
Pending Action: Convert  Pending Unlock Action: None
Requested Mode: Exclusive  Blocking Mode: No Lock
PR &gt; Gets: 0  Fails: 0    Waits Total: 0us  Max: 0us  Avg: 0ns
EX &gt; Gets: 1  Fails: 0    Waits Total: 544us  Max: 544us  Avg: 544185ns
Disk Refreshes: 1
    </pre> <p>With this debugging infrastructure in place, users can debug hang issues as follows:</p> <p> <br/> * Dump the busy fs locks for all the OCFS2 volumes on the node with hanging processes. If no locks are found, then the problem is not related to O2DLM.</p> <p>* Dump the corresponding dlm lock for all the busy fs locks. Note down the owner (master) of all the locks.</p> <p>* Dump the dlm locks on the master node for each lock.</p> <p>At this stage, one should note that the hanging node is waiting to get an AST from the master. The master, on the other hand, cannot send the AST until the current holder has down converted that lock, which it will do upon receiving a Blocking AST. However, a node can only down convert if all the lock holders have stopped using that lock. After dumping the dlm lock on the master node, identify the current lock holder and dump both the dlm and fs locks on that node.</p> <p>The trick here is to see whether the Blocking AST message has been relayed to file system. If not, the problem is in the dlm layer. If it has, then the most common reason would be a lock holder, the count for which is maintained in the fs lock.</p> <p>At this stage, printing the list of process helps.</p>  <pre>$ ps -e -o pid,stat,comm,wchan=WIDE-WCHAN-COLUMN
    </pre> <p>Make a note of all D state processes. At least one of them is responsible for the hang on the first node.</p> <p>The challenge then is to figure out why those processes are hanging. Failing that, at least get enough information (like alt-sysrq t output) for the kernel developers to review. What to do next depends on where the process is hanging. If it is waiting for the I/O to complete, the problem could be anywhere in the I/O subsystem, from the block device layer through the drivers to the disk array. If the hang concerns a user lock (<a href="/docs/linux/man/2-flock/">flock</a>(2)), the problem could be in the user’s application. A possible solution could be to kill the holder. If the hang is due to tight or fragmented memory, free up some memory by killing non-essential processes.</p> <p>The thing to note is that the symptom for the problem was on one node but the cause is on another. The issue can only be resolved on the node holding the lock. Sometimes, the best solution will be to reset that node. Once killed, the O2DLM recovery process will clear all locks owned by the dead node and let the cluster continue to operate. As harsh as that sounds, at times it is the only solution. The good news is that, by following the trail, you now have enough information to file a bug and get the real issue resolved.</p>  </dd> 
<dt><b>NFS EXPORTING</b></dt> 
<dd>OCFS2 volumes can be exported as NFS volumes. This support is limited to NFS version 3, which translates to Linux kernel version 2.4 or later. <p>If the version of the Linux kernel on the system exporting the volume is older than <b>2.6.30</b>, then the NFS clients must mount the volumes using the <i>nordirplus</i> mount option. This disables the READDIRPLUS RPC call to workaround a bug in NFSD, detailed in the following link:</p>  <pre>http://oss.oracle.com/pipermail/ocfs2-announce/2008-June/000025.html
    </pre> <p>Users running NFS version 2 can export the volume after having disabled subtree checking (mount option no_subtree_check). Be warned, disabling the check has security implications (documented in the <a href="/docs/linux/man/5-exports/">exports</a>(5) man page) that users must evaluate on their own.</p>  </dd> 
<dt><b>FILE SYSTEM LIMITS</b></dt> 
<dd>OCFS2 has no intrinsic limit on the total number of files and directories in the file system. In general, it is only limited by the size of the device. But there is one limit imposed by the current filesystem. It can address at most four billion clusters. A file system with 1MB cluster size can go up to 4PB, while a file system with a 4KB cluster size can address up to 16TB.  </dd> 
<dt><b>SYSTEM OBJECTS</b></dt> 
<dd>The OCFS2 file system stores its internal meta-data, including bitmaps, journals, etc., as system files. These are grouped in a system directory. These files and directories are not accessible via the file system interface but can be viewed using the <b>debugfs.ocfs2(8)</b> tool. <p>To list the system directory (referred to as double-slash), do:</p>  <pre># debugfs.ocfs2 -R &quot;ls -l //&quot; /dev/sde1
        66     drwxr-xr-x  10  0  0         3896 19-Jul-2011 13:36 .
        66     drwxr-xr-x  10  0  0         3896 19-Jul-2011 13:36 ..
        67     -rw-r--r--   1  0  0            0 19-Jul-2011 13:36 bad_blocks
        68     -rw-r--r--   1  0  0      1179648 19-Jul-2011 13:36 global_inode_alloc
        69     -rw-r--r--   1  0  0         4096 19-Jul-2011 14:35 slot_map
        70     -rw-r--r--   1  0  0      1048576 19-Jul-2011 13:36 heartbeat
        71     -rw-r--r--   1  0  0  53686960128 19-Jul-2011 13:36 global_bitmap
        72     drwxr-xr-x   2  0  0         3896 25-Jul-2011 15:05 orphan_dir:0000
        73     drwxr-xr-x   2  0  0         3896 19-Jul-2011 13:36 orphan_dir:0001
        74     -rw-r--r--   1  0  0      8388608 19-Jul-2011 13:36 extent_alloc:0000
        75     -rw-r--r--   1  0  0      8388608 19-Jul-2011 13:36 extent_alloc:0001
        76     -rw-r--r--   1  0  0    121634816 19-Jul-2011 13:36 inode_alloc:0000
        77     -rw-r--r--   1  0  0            0 19-Jul-2011 13:36 inode_alloc:0001
        77     -rw-r--r--   1  0  0    268435456 19-Jul-2011 13:36 journal:0000
        79     -rw-r--r--   1  0  0    268435456 19-Jul-2011 13:37 journal:0001
        80     -rw-r--r--   1  0  0            0 19-Jul-2011 13:36 local_alloc:0000
        81     -rw-r--r--   1  0  0            0 19-Jul-2011 13:36 local_alloc:0001
        82     -rw-r--r--   1  0  0            0 19-Jul-2011 13:36 truncate_log:0000
        83     -rw-r--r--   1  0  0            0 19-Jul-2011 13:36 truncate_log:0001
    </pre> <p>The file names that end with numbers are slot specific and are referred to as node-local system files. The set of node-local files used by a node can be determined from the slot map. To list the slot map, do:</p>  <pre># debugfs.ocfs2 -R &quot;slotmap&quot; /dev/sde1
    Slot#    Node#
        0       32
        1       35
        2       40
        3       31
        4       34
        5       33
    </pre> <p>For more information, refer to the OCFS2 support guides available in the Documentation section at http://oss.oracle.com/projects/ocfs2.</p>  </dd> 
<dt><b>HEARTBEAT, QUORUM, AND FENCING</b></dt> 
<dd>Heartbeat is an essential component in any cluster. It is charged with accurately designating nodes as dead or alive. A mistake here could lead to a cluster hang or a corruption. <p><i>o2hb</i> is the disk heartbeat component of <b>o2cb</b>. It periodically updates a timestamp on disk, indicating to others that this node is alive. It also reads all the timestamps to identify other live nodes. Other cluster components, like <i>o2dlm</i> and <i>o2net</i>, use the <i>o2hb</i> service to get node up and down events.</p> <p>The quorum is the group of nodes in a cluster that is allowed to operate on the shared storage. When there is a failure in the cluster, nodes may be split into groups that can communicate in their groups and with the shared storage but not between groups. <i>o2quo</i> determines which group is allowed to continue and initiates fencing of the other group(s).</p> <p>Fencing is the act of forcefully removing a node from a cluster. A node with OCFS2 mounted will fence itself when it realizes that it does not have quorum in a degraded cluster. It does this so that other nodes won’t be stuck trying to access its resources.</p> <p><b>o2cb</b> uses a machine reset to fence. This is the quickest route for the node to rejoin the cluster.</p>  </dd> 
<dt><b>PROCESSES</b></dt> 

</dl> <dl> 
<dt><b>[o2net]</b></dt> 
<dd>One per node. It is a work-queue thread started when the cluster is brought on-line and stopped when it is off-lined. It handles network communication for all mounts. It gets the list of active nodes from O2HB and sets up a TCP/IP communication channel with each live node. It sends regular keep-alive packets to detect any interruption on the channels.  </dd> 
<dt><b>[user_dlm]</b></dt> 
<dd>One per node. It is a work-queue thread started when dlmfs is loaded and stopped when it is unloaded (dlmfs is a synthetic file system that allows user space processes to access the in-kernel dlm).  </dd> 
<dt><b>[ocfs2_wq]</b></dt> 
<dd>One per node. It is a work-queue thread started when the OCFS2 module is loaded and stopped when it is unloaded. It is assigned background file system tasks that may take cluster locks like flushing the truncate log, orphan directory recovery and local alloc recovery. For example, orphan directory recovery runs in the background so that it does not affect recovery time.  </dd> 
<dt><b>[o2hb-14C29A7392]</b></dt> 
<dd>One per heartbeat device. It is a kernel thread started when the heartbeat region is populated in configfs and stopped when it is removed. It writes every two seconds to a block in the heartbeat region, indicating that this node is alive. It also reads the region to maintain a map of live nodes. It notifies subscribers like o2net and o2dlm of any changes in the live node map.  </dd> 
<dt><b>[ocfs2dc]</b></dt> 
<dd>One per mount. It is a kernel thread started when a volume is mounted and stopped when it is unmounted. It downgrades locks in response to blocking ASTs (BASTs) requested by other nodes.  </dd> 
<dt><b>[jbd2/sdf1-97]</b></dt> 
<dd>One per mount. It is part of JBD2, which OCFS2 uses for journaling.  </dd> 
<dt><b>[ocfs2cmt]</b></dt> 
<dd>One per mount. It is a kernel thread started when a volume is mounted and stopped when it is unmounted. It works with kjournald2.  </dd> 
<dt><b>[ocfs2rec]</b></dt> 
<dd>It is started whenever a node has to be recovered. This thread performs file system recovery by replaying the journal of the dead node. It is scheduled to run after dlm recovery has completed.  </dd> 
<dt><b>[dlm_thread]</b></dt> 
<dd>One per dlm domain. It is a kernel thread started when a dlm domain is created and stopped when it is destroyed. This thread sends ASTs and blocking ASTs in response to lock level convert requests. It also frees unused lock resources.  </dd> 
<dt><b>[dlm_reco_thread]</b></dt> 
<dd>One per dlm domain. It is a kernel thread that handles dlm recovery when another node dies. If this node is the dlm recovery master, it re-masters every lock resource owned by the dead node.  </dd> 
<dt><b>[dlm_wq]</b></dt> 
<dd>One per dlm domain. It is a work-queue thread that o2dlm uses to queue blocking tasks.</dd>
</dl> 
<dl> 
<dt><b>FUTURE WORK</b></dt> 
<dd>File system development is a never ending cycle. Faster and larger disks, faster and more number of processors, larger caches, etc. keep changing the sweet spot for performance forcing developers to rethink long held beliefs. Add to that new use cases, which forces developers to be innovative in providing solutions that melds seamlessly with existing semantics. <p>We are currently looking to add features like transparent compression, transparent encryption, delayed allocation, multi-device support, etc. as well as work on improving performance on newer generation machines.</p> <p>If you are interested in contributing, email the development team at ocfs2-devel@oss.oracle.com.</p>  </dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>The principal developers of the OCFS2 file system, its tools and the O2CB cluster stack, are <i>Joel Becker</i>, <i>Zach Brown</i>, <i>Mark Fasheh</i>, <i>Jan Kara</i>, <i>Kurt Hackel</i>, <i>Tao Ma</i>, <i>Sunil Mushran</i>, <i>Tiger Yang</i> and <i>Tristan Ye</i>.</p>
<p>Other developers who have contributed to the file system via bug fixes, testing, etc. are <i>Wim Coekaerts</i>, <i>Srinivas Eeda</i>, <i>Coly Li</i>, <i>Jeff Mahoney</i>, <i>Marcos Matsunaga</i>, <i>Goldwyn Rodrigues</i>, <i>Manish Singh</i> and <i>Wengang Wang</i>.</p>
<p>The members of the Linux Cluster community including <i>Andrew Beekhof</i>, <i>Lars Marowsky-Bree</i>, <i>Fabio Massimo Di Nitto</i> and <i>David Teigland</i>.</p>
<p>The members of the Linux File system community including <i>Christoph Hellwig</i> and <i>Chris Mason</i>.</p>
<p>The corporations that have contributed resources for this project including <i>Oracle</i>, <i>SUSE Labs</i>, <i>EMC</i>, <i>Emulex</i>, <i>HP</i>, <i>IBM</i>, <i>Intel</i> and <i>Network Appliance</i>.</p>
 <h2>SEE ALSO</h2>
<p><b>debugfs.ocfs2(8)</b> <b>fsck.ocfs2(8)</b> <b>fsck.ocfs2.checks(8)</b> <b>mkfs.ocfs2(8)</b> <b>mount.ocfs2(8)</b> <b>mounted.ocfs2(8)</b> <b>o2cluster(8)</b> <b><a href="/docs/linux/man/8-o2image/">o2image</a>(8)</b> <b><a href="/docs/linux/man/1-o2info/">o2info</a>(1)</b> <b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b> <b>o2cb(8)</b> <b>o2cb.sysconfig(5)</b> <b>o2hbmonitor(8)</b> <b>ocfs2.cluster.conf(5)</b> <b>tunefs.ocfs2(8)</b></p>
 <h2>AUTHOR</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2004, 2012 Oracle. All rights reserved.</p>
