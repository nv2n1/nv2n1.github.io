---

title: "libblkid(3)"
name: "libblkid"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libblkid/"
description: "libblkid – block device identification library"
---

<p>libblkid – block device identification library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;blkid.h&gt;</code></pre><p>cc file.c -lblkid</p><h2>DESCRIPTION</h2>
<p>The <b>libblkid</b> library is used to identify block devices (disks) as to their content (e.g., filesystem type) as well as extracting additional information such as filesystem labels/volume names, unique identifiers/serial numbers. A common use is to allow use of <b>LABEL=</b> and <b>UUID=</b> tags instead of hard-coding specific block device names into configuration files. See list of all available tags in <b>TAGS</b> section.</p>
<p>The low-level part of the library also allows the extraction of information about partitions and block device topology.</p>
<p>The high-level part of the library keeps information about block devices in a cache file and is verified to still be valid before being returned to the user (if the user has read permission on the raw block device, otherwise not). The cache file also allows unprivileged users (normally anyone other than root, or those not in the &quot;disk&quot; group) to locate devices by label/id. The standard location of the cache file can be overridden by the environment variable <b>BLKID_FILE</b>.</p>
<p>In situations where one is getting information about a single known device, it does not impact performance whether the cache is used or not (unless you are not able to read the block device directly).</p>
<p>The high-level part of the library supports two methods to determine <b>LABEL/UUID</b>. It reads information directly from a block device or reads information from /dev/disk/by-* udev symlinks. The udev is preferred method by default.</p>
<p>If you are dealing with multiple devices, use of the cache is highly recommended (even if empty) as devices will be scanned at most one time and the on-disk cache will be updated if possible.</p>
<p>In some cases (modular kernels), block devices are not even visible until after they are accessed the first time, so it is critical that there is some way to locate these devices without enumerating only visible devices, so the use of the cache file is <b>required</b> in this situation.</p> <h2>CONFIGURATION FILE</h2>
<p>The standard location of the <i>/etc/blkid.conf</i> config file can be overridden by the environment variable <b>BLKID_CONF</b>. For more details about the config file see <b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8) man page.</p> <h2>TAGS</h2>
<p>All available tags are listed below. Not all tags are supported for all file systems. To enable a tag, set one of the following flags with <b>blkid_probe_set_superblocks_flags</b>():</p>
<p>BLKID_SUBLKS_TYPE</p> 
<p>•TYPE - filesystem type</p> <p>BLKID_SUBLKS_SECTYPE</p> 
<p>•SEC_TYPE - secondary filesystem type</p> <p>BLKID_SUBLKS_LABEL</p> 
<p>•LABEL - filesystem label</p> <p>BLKID_SUBLKS_LABELRAW</p> 
<p>•LABEL_RAW - raw label from FS superblock</p> <p>BLKID_SUBLKS_UUID</p> 
<p>•UUID - filesystem UUID (lower case)</p>

<p>•UUID_SUB - pool member UUID or device item UUID, etc. (e.g., zfs, btrfs, ...)</p>

<p>•LOGUUID - external log UUID (e.g. xfs)</p> <p>BLKID_SUBLKS_UUIDRAW</p> 
<p>•UUID_RAW - raw UUID from FS superblock</p> <p>BLKID_SUBLKS_USAGE</p> 
<p>•USAGE - usage string: &quot;raid&quot;, &quot;filesystem&quot;, etc.</p> <p>BLKID_SUBLKS_VERSION</p> 
<p>•VERSION - filesystem version</p> <p>BLKID_SUBLKS_MAGIC</p> 
<p>•SBMAGIC - super block magic string</p>

<p>•SBMAGIC_OFFSET - offset of SBMAGIC</p> <p>BLKID_SUBLKS_FSINFO</p> 
<p>•FSSIZE - size of filesystem. Note that for XFS this will return the same value as lsblk (without XFS’s metadata), but for ext4 it will return the size with metadata and for BTRFS will not count overhead of RAID configuration (redundant data).</p>

<p>•FSLASTBLOCK - last fsblock/total number of fsblocks</p>

<p>•FSBLOCKSIZE - file system block size</p> <p>The following tags are always enabled</p> 
<p>•BLOCK_SIZE - minimal block size accessible by file system</p>

<p>•MOUNT - cluster mount name (ocfs only)</p>

<p>•EXT_JOURNAL - external journal UUID</p>

<p>•SYSTEM_ID - ISO9660 system identifier</p>

<p>•VOLUME_SET_ID - ISO9660 volume set identifier</p>

<p>•DATA_PREPARER_ID - ISO9660 data identifier</p>

<p>•PUBLISHER_ID - ISO9660 publisher identifier</p>

<p>•APPLICATION_ID - ISO9660 application identifier</p>

<p>•BOOT_SYSTEM_ID - ISO9660 boot system identifier</p> <h2>AUTHORS</h2>
<p><b>libblkid</b> was written by Andreas Dilger for the ext2 filesystem utilities, with input from Ted Ts’o. The library was subsequently heavily modified by Ted Ts’o.</p>
<p>The low-level probing code was rewritten by Karel Zak.</p> <h2>COPYING</h2>
<p><b>libblkid</b> is available under the terms of the GNU Library General Public License (LGPL), version 2 (or at your discretion any later version).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8), <b><a href="/docs/linux/man/8-findfs/">findfs</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>libblkid</b> library is part of the util-linux package since version 2.15. It can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
