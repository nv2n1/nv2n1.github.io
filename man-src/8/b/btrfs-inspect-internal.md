---
title: "btrfs-inspect-internal(8)"
name: "btrfs-inspect-internal"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-inspect-internal/"
description: "btrfs-inspect-internal – query various internal information"
---

<p>btrfs-inspect-internal – query various internal information</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs inspect-internal &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command group provides an interface to query internal information. The functionality ranges from a simple UI to an ioctl or a more complex query that assembles the result from several internal structures. The latter usually requires calls to privileged ioctls.</p> <h2>SUBCOMMAND</h2> <dl> 
<dt><b>dump-super [options] &lt;device&gt; [device...]</b></dt> 
<dd>Show btrfs superblock information stored on given devices in textual form. By default the first superblock is printed, more details about all copies or additional backup data can be printed. <p>Besides verification of the filesystem signature, there are no other sanity checks. The superblock checksum status is reported, the device item and filesystem UUIDs are checked and reported.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The meaning of option <i>-s</i> has changed in version 4.8 to be consistent with other tools to specify superblock copy rather the offset. The old way still works, but prints a warning. Please update your scripts to use <i>--bytenr</i> instead. The option <i>-i</i> has been deprecated.</p><p><b>Options</b></p> <dl> 
<dt><b>-f|--full</b></dt> 
<dd>print full superblock information, including the system chunk array and backup roots</dd> 
<dt><b>-a|--all</b></dt> 
<dd>print information about all present superblock copies (cannot be used together with <i>-s</i> option)</dd>
</dl>

<dl> 
<dt><b>-i</b><i> &lt;super&gt;</i></dt> 
<dd>(deprecated since 4.8, same behaviour as <i>--super</i>)</dd> 
<dt><b>--bytenr</b><i> &lt;bytenr&gt;</i></dt> 
<dd>specify offset to a superblock in a non-standard location at <i>bytenr</i>, useful for debugging (disables the <i>-f</i> option) <p>If there are multiple options specified, only the last one applies.</p> </dd>
</dl>

<dl> 
<dt><b>-F|--force</b></dt> 
<dd>attempt to print the superblock even if a valid BTRFS signature is not found; the result may be completely wrong if the data does not resemble a superblock</dd> 
<dt><b>-s|--super &lt;bytenr&gt;</b></dt> 
<dd>(see compatibility note above) <p>specify which mirror to print, valid values are 0, 1 and 2 and the superblock must be present on the device with a valid signature, can be used together with <i>--force</i></p> </dd>
</dl>
<dl> 
<dt><b>dump-tree [options] &lt;device&gt; [device...]</b></dt> 
<dd>Dump tree structures from a given device in textual form, expand keys to human readable equivalents where possible. This is useful for analyzing filesystem state or inconsistencies and has a positive educational effect on understanding the internal filesystem structure. <p><b>Note:</b></p> </dd>
</dl> <p>By default contains file names, consider that if you're asked to send the dump for analysis and use <i>--hide-names</i> eventually. Does not contain file data.</p><p>Special characters in file names, xattr names and values are escaped, in the C style like <b>\n</b> and octal encoding <b>\NNN</b>.</p>
<p><b>Options</b></p> <dl> 
<dt><b>-e|--extents</b></dt> 
<dd>print only extent-related information: extent and device trees</dd> 
<dt><b>-d|--device</b></dt> 
<dd>print only device-related information: tree root, chunk and device trees</dd> 
<dt><b>-r|--roots</b></dt> 
<dd>print only short root node information, i.e. the root tree keys</dd> 
<dt><b>-R|--backups</b></dt> 
<dd>same as <i>--roots</i> plus print backup root info, i.e. the backup root keys and the respective tree root block offset</dd> 
<dt><b>-u|--uuid</b></dt> 
<dd>print only the uuid tree information, empty output if the tree does not exist</dd>
</dl>

<dl> 
<dt><b>-b</b><i> &lt;block_num&gt;</i></dt> 
<dd>print info of the specified block only, can be specified multiple times</dd> 
<dt><b>--follow</b></dt> 
<dd>use with <i>-b</i>, print all children tree blocks of <i>&lt;block_num&gt;</i></dd> 
<dt><b>--dfs</b></dt> 
<dd>(default up to 5.2) <p>use depth-first search to print trees, the nodes and leaves are intermixed in the output</p> </dd> 
<dt><b>--bfs</b></dt> 
<dd>(default since 5.3) <p>use breadth-first search to print trees, the nodes are printed before all leaves</p> </dd> 
<dt><b>--hide-names</b></dt> 
<dd>print a placeholder <i>HIDDEN</i> instead of various names, useful for developers to inspect the dump while keeping potentially sensitive information hidden <p>This is:</p> </dd>
</dl> <ul> <li>directory entries (files, directories, subvolumes)</li> <li>default subvolume</li> <li>extended attributes (name, value)</li> <li>hardlink names (if stored inside another item or as extended references in standalone items)</li>
</ul>
<p><b>Note:</b></p> <p>Lengths are not hidden because they can be calculated from the item size anyway.</p><dl> 
<dt><b>--csum-headers</b></dt> 
<dd>print b-tree node checksums stored in headers (metadata)</dd> 
<dt><b>--csum-items</b></dt> 
<dd>print checksums stored in checksum items (data)</dd> 
<dt><b>--noscan</b></dt> 
<dd>do not automatically scan the system for other devices from the same filesystem, only use the devices provided as the arguments</dd> 
<dt><b>-t</b><i> &lt;tree_id&gt;</i></dt> 
<dd>print only the tree with the specified ID, where the ID can be numerical or common name in a flexible human readable form <p>The tree id name recognition rules:</p> </dd>
</dl> <ul> <li>case does not matter</li> <li>the C source definition, e.g. BTRFS_ROOT_TREE_OBJECTID</li> <li>short forms without BTRFS_ prefix, without _TREE and _OBJECTID suffix, e.g. ROOT_TREE, ROOT</li> <li>convenience aliases, e.g. DEVICE for the DEV tree, CHECKSUM for CSUM</li> <li>unrecognized ID is an error</li>
</ul>
<dl> 
<dt><b>inode-resolve [-v] &lt;ino&gt; &lt;path&gt;</b></dt> 
<dd>(needs root privileges) <p>resolve paths to all files with given inode number <i>ino</i> in a given subvolume at <i>path</i>, i.e. all hardlinks</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-v</b></dt> 
<dd>(deprecated) alias for global <i>-v</i> option</dd>
</dl>
<dl> 
<dt><b>logical-resolve [-Pvo] [-s &lt;bufsize&gt;] &lt;logical&gt; &lt;path&gt;</b></dt> 
<dd>(needs root privileges) <p>resolve paths to all files at given <i>logical</i> address in the linear filesystem space</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-P</b></dt> 
<dd>skip the path resolving and print the inodes instead</dd> 
<dt><b>-o</b></dt> 
<dd>ignore offsets, find all references to an extent instead of a single block. Requires kernel support for the V2 ioctl (added in 4.15). The results might need further processing to filter out unwanted extents by the offset that is supposed to be obtained by other means.</dd> 
<dt><b>-s</b><i> &lt;bufsize&gt;</i></dt> 
<dd>set internal buffer for storing the file names to <i>bufsize</i>, default is 64KiB, maximum 16MiB. Buffer sizes over 64KiB require kernel support for the V2 ioctl (added in 4.15).</dd> 
<dt><b>-v</b></dt> 
<dd>(deprecated) alias for global <i>-v</i> option</dd>
</dl>
<dl> 
<dt><b>list-chunks [options] &lt;path&gt;</b></dt> 
<dd>(needs root privileges) <p>Enumerate chunks on all devices. The chunks represent the physical range on devices (not to be confused with block groups that represent the logical ranges, but the terms are often used interchangeably).</p> <p>Example output:</p> </dd>
</dl> 
<pre>Devid PNumber      Type/profile    PStart    Length      PEnd LNumber    LStart Usage%
----- ------- ----------------- --------- --------- --------- ------- --------- ------
    1       1       Data/single   1.00MiB  84.00MiB  85.00MiB      68 191.60GiB  62.77
    1       2     System/DUP     85.00MiB  32.00MiB 117.00MiB      39 140.17GiB   0.05
    1       3     System/DUP    117.00MiB  32.00MiB 149.00MiB      40 140.17GiB   0.05
    1       4   Metadata/DUP    149.00MiB 192.00MiB 341.00MiB      59 188.41GiB  45.00
    1       5   Metadata/DUP    341.00MiB 192.00MiB 533.00MiB      60 188.41GiB  45.00
    1       6       Data/single 533.00MiB   1.00GiB   1.52GiB      49 169.91GiB  72.23
    1       7       Data/single   1.52GiB  16.00MiB   1.54GiB      69 191.68GiB  79.83
    1       8       Data/single   1.54GiB   1.00GiB   2.54GiB      17 100.90GiB  46.39
    1       9       Data/single   2.54GiB   1.00GiB   3.54GiB      16  99.90GiB  40.68
    1      10       Data/single   3.54GiB   1.00GiB   4.54GiB       1  71.40GiB  62.97
    1      11       Data/single   4.54GiB   1.00GiB   5.54GiB      33 125.04GiB  26.00
    1      12       Data/single   5.54GiB   1.00GiB   6.54GiB      50 170.91GiB  60.44
    1      13       Data/single   6.54GiB 512.00MiB   7.04GiB      63 189.16GiB  67.34
    1      14       Data/single   7.04GiB   1.00GiB   8.04GiB      51 171.91GiB  70.94
</pre>

<ul> <li><i>Devid</i> -- the device id</li> <li><i>PNumber</i> -- the number of the chunk on the device (in order)</li> <li><i>Type/profile</i> -- the chunk type and profile</li> <li><i>PStart</i> -- the chunk start on the device</li> <li><i>Length</i> -- the chunk length (same for physical and logical address space)</li> <li><i>PEnd</i> -- the chunk end, effectively <i>PStart + Length</i></li> <li><i>LNumber</i> -- the number of the chunk, in the logical address space of the whole filesystem</li> <li><i>LStart</i> -- the chunk start in the logical address space of the whole filesystem, as it's a single space it's also called <i>offset</i></li> <li><i>Usage</i> -- chunk usage, percentage of used data/metadata of the chunk length</li>
</ul>
<p>The chunks in the output can be sorted by one or more sorting criteria, evaluated as specified, in the ascending order (or descending when used like <i>-devid,-pstart</i>). By default the chunks are sorted by <i>devid</i> and <i>pstart</i>, this is most convenient for single device filesystems.</p>
<p>On multi-device filesystems it's up to the user what is preferred as the layout of chunks on e.g. striped profiles (RAID0 etc) cannot be easily represented. A logical view with corresponding underlying structure would be better, but sorting by <i>lstart,devid</i> at least groups devices of the given logical range. Can be also combined with <i>usage</i>.</p>
<p>This output can provide information for balance filters.</p>
<p><b>Options</b></p> <dl> 
<dt><b>--sort</b><i> MODE</i></dt> 
<dd>sort by a column (ascending, prepend '-' for descending): <p>MODE is a comma separated list of:</p> </dd>
</dl> <p><i>devid</i> - by device id (default, with pstart)</p><p><i>pstart</i> - physical start (relative to the beginning of the device)</p>
<p><i>lstart</i> - logical offset (in the logical address space)</p>
<p><i>usage</i> - by chunk usage (percentage)</p>
<p><i>length</i> - by chunk length</p>
<p><i>type</i> - by chunk type (data, metadata, system)</p>
<p><i>profile</i> - by chunk profile (single, DUP, RAID0, RAID1, ...)</p>
<dl> 
<dt><b>--raw</b></dt> 
<dd>raw numbers in bytes, without the <i>B</i> suffix</dd> 
<dt><b>--human-readable</b></dt> 
<dd>print human friendly numbers, base 1024, this is the default</dd> 
<dt><b>--iec</b></dt> 
<dd>select the 1024 base for the following options, according to the IEC standard</dd> 
<dt><b>--si</b></dt> 
<dd>select the 1000 base for the following options, according to the SI standard</dd> 
<dt><b>--kbytes</b></dt> 
<dd>show sizes in KiB, or kB with --si</dd> 
<dt><b>--mbytes</b></dt> 
<dd>show sizes in MiB, or MB with --si</dd> 
<dt><b>--gbytes</b></dt> 
<dd>show sizes in GiB, or GB with --si</dd> 
<dt><b>--tbytes</b></dt> 
<dd>show sizes in TiB, or TB with --si</dd>
</dl>
<dl> 
<dt><b>map-swapfile [options] &lt;file&gt;</b></dt> 
<dd>(needs root privileges) <p>Find device-specific physical offset of <i>file</i> that can be used for hibernation. Also verify that the <i>file</i> is suitable as a swapfile. See also command <b>btrfs filesystem mkswapfile</b> and the Swapfile feature &lt;&gt; description.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Do not use <b>filefrag</b> or <i>FIEMAP</i> ioctl values reported as physical, this is different due to internal filesystem mappings. The hibernation expects offset relative to the physical block device.</p><p><b>Options</b></p> <dl> 
<dt><b>-r|--resume-offset</b></dt> 
<dd>print only the value suitable as resume offset for file <b>/sys/power/resume_offset</b></dd>
</dl>
<dl> 
<dt><b>min-dev-size [options] &lt;path&gt;</b></dt> 
<dd>(needs root privileges) <p>return the minimum size the device can be shrunk to, without performing any resize operation, this may be useful before executing the actual resize operation</p> <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>--id</b><i> &lt;id&gt;</i></dt> 
<dd>specify the device <i>id</i> to query, default is 1 if this option is not used</dd>
</dl>
<dl> 
<dt><b>rootid &lt;path&gt;</b></dt> 
<dd>for a given file or directory, return the containing tree root id, but for a subvolume itself return its own tree id (i.e. subvol id) <p><b>Note:</b></p> </dd>
</dl> <p>The result is undefined for the so-called empty subvolumes (identified by inode number 2), but such a subvolume does not contain any files anyway</p><dl> 
<dt><b>subvolid-resolve &lt;subvolid&gt; &lt;path&gt;</b></dt> 
<dd>(needs root privileges) <p>resolve the absolute path of the subvolume id <i>subvolid</i></p> </dd> 
<dt><b>tree-stats [options] &lt;device&gt;</b></dt> 
<dd>(needs root privileges) <p>Print sizes and statistics of trees. This takes a device as an argument and not a mount point unlike other commands.</p> <p><b>Note:</b></p> </dd>
</dl> <p>In case the the filesystem is still mounted it's possible to run the command but the results may be inaccurate or various errors may be printed in case there are ongoing writes to the filesystem. A warning is printed in such case.</p><p><b>Options</b></p> <dl> 
<dt><b>-b|--raw</b></dt> 
<dd>raw numbers in bytes, without the <i>B</i> suffix</dd>
</dl>

<dl> 
<dt><b>-t</b><i> &lt;tree_id&gt;</i></dt> 
<dd>print only the tree with the specified ID, where the ID can be numerical or common name in a flexible human readable form <p>The tree id name recognition rules:</p> </dd>
</dl> <ul> <li>case does not matter</li> <li>the C source definition, e.g. BTRFS_ROOT_TREE_OBJECTID</li> <li>short forms without BTRFS_ prefix, without _TREE and _OBJECTID suffix, e.g. ROOT_TREE, ROOT</li> <li>convenience aliases, e.g. DEVICE for the DEV tree, CHECKSUM for CSUM</li> <li>unrecognized ID is an error</li>
</ul>
<dl> 
<dt><b>--human-readable</b></dt> 
<dd>print human friendly numbers, base 1024, this is the default</dd> 
<dt><b>--iec</b></dt> 
<dd>select the 1024 base for the following options, according to the IEC standard</dd> 
<dt><b>--si</b></dt> 
<dd>select the 1000 base for the following options, according to the SI standard</dd> 
<dt><b>--kbytes</b></dt> 
<dd>show sizes in KiB, or kB with --si</dd> 
<dt><b>--mbytes</b></dt> 
<dd>show sizes in MiB, or MB with --si</dd> 
<dt><b>--gbytes</b></dt> 
<dd>show sizes in GiB, or GB with --si</dd> 
<dt><b>--tbytes</b></dt> 
<dd>show sizes in TiB, or TB with --si</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><b>btrfs inspect-internal</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
