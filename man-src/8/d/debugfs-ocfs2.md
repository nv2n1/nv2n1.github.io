---
title: "debugfs.ocfs2(8)"
name: "debugfs-ocfs2"
section: "8"
letter: "d"
url: "/docs/linux/man/8-debugfs-ocfs2/"
description: "debugfs.ocfs2 – OCFS2 file system debugger."
---

<p>debugfs.ocfs2 – OCFS2 file system debugger.</p> <h2>SYNOPSIS</h2>
<p>debugfs.ocfs2 [-f cmdfile] [-R command] [-s backup] [-nwV?] [device]</p><dl> 
<dt><b>debugfs.ocfs2</b> <b>-l</b> [<i>tracebit</i> ... [<b>allow</b>|<b>off</b>|<b>deny</b>]] ...</dt> 
 
<dt><b>debugfs.ocfs2</b> <b>-d, --decode</b> <i>lockname</i></dt> 
 
<dt><b>debugfs.ocfs2</b> <b>-e, --encode</b><b> </b><i>lock_type block_num [generation | parent]</i></dt> 

</dl><h2>DESCRIPTION</h2>
<p>The <b>debugfs.ocfs2</b> program is an interactive file system debugger useful in displaying on-disk <b>OCFS2</b> filesystem structures on the specified <i>device</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --decode</b> <i>lockname</i></dt> 
<dd>Display the information encoded in the <i>lockname</i>.  </dd> 
<dt><b>-e, --encode</b> <i>lock_type block_num [generation | parent]</i></dt> 
<dd>Display the lockname obtained by encoding the arguments provided.  </dd> 
<dt><b>-f, --file</b> <i>cmdfile</i></dt> 
<dd>Executes the debugfs commands in <i>cmdfile</i>.  </dd> 
<dt><b>-i, --image</b></dt> 
<dd>Specifies device is an o2image file created by <i>o2image</i> tool.  </dd> 
<dt><b>-l</b> [<i>tracebit</i> ... [<b>allow</b>|<b>off</b>|<b>deny</b>]] ...</dt> 
<dd>Control <b>OCFS2</b> filesystem tracing by enabling and disabling trace bits. Do <i>debugfs.ocfs2 -l</i> to get the list of all trace bits.  </dd> 
<dt><b>-n, --noprompt</b></dt> 
<dd>Hide prompt.  </dd> 
<dt><b>-R, --request</b> <i>command</i></dt> 
<dd>Executes a single debugfs command.  </dd> 
<dt><b>-s, --superblock</b> <i>backup-number</i></dt> 
<dd><i>mkfs.ocfs2</i> makes up to 6 backup copies of the superblock at offsets 1G, 4G, 16G, 64G, 256G and 1T depending on the size of the volume. Use this option to specify the backup, 1 thru 6, to use to open the volume.  </dd> 
<dt><b>-w, --write</b></dt> 
<dd>Opens the filesystem in <i>RW</i> mode. By default the filesystem is opened in <i>RO</i> mode.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version and exit.  </dd> 
<dt><b>-?, --help</b></dt> 
<dd>Displays help and exit.  </dd>
</dl> <h2>SPECIFYING FILES</h2>
<p>Many <b>debugfs.ocfs2</b> commands take a <i>filespec</i> as an argument to specify an inode (as opposed to a pathname) in the filesystem which is currently opened by <b>debugfs.ocfs2</b>. The <i>filespec</i> argument may be specified in two forms. The first form is an inode number or lockname surrounded by angle brackets, e.g., &lt;32&gt;. The second form is a pathname; if the pathname is prefixed by a forward slash ('/'), then it is interpreted relative to the root of the filesystem which is currently opened by <b>debugfs.ocfs2</b>. If not, the path is interpreted relative to the current working directory as maintained by <b>debugfs.ocfs2</b>, which can be modified using the command <i>cd</i>. If the pathname is prefixed by a double forward slash ('//'), then it is interpreted relative to the root of the system directory of the filesystem opened by <b>debugfs.ocfs2</b>.</p>
 <h2>LOCKNAMES</h2>
<p>Locknames are specially formatted strings used by the file system to uniquely identify objects in the filesystem. Most locknames used by <i>OCFS2</i> are generated using the inode number and its generation number and can be decoded using the <i>decode</i> command or used directly in place of an inode number in commands requiring a <i>filespec</i>. Like inode numbers, locknames need to be enclosed in angle brackets, e.g., &lt;M000000000000000040c40c044069cf&gt;. Use the <i>encode</i> command to generate all possible locknames for an object.</p>
 <h2>COMMANDS</h2>
<p>This is a list of the commands which debugfs.ocfs2 supports.</p>

<dl> 
<dt><i>bmap filespec logical_block</i></dt> 
<dd>Display the physical block number corresponding to the logical block number <i>logical_block</i> in the inode <i>filespec</i>.  </dd> 
<dt><i>cat filespec</i></dt> 
<dd>Dump the contents of inode <i>filespec</i> to stdout.  </dd> 
<dt><i>cd filespec</i></dt> 
<dd>Change the current working directory to <i>filespec</i>.  </dd> 
<dt><i>chroot filespec</i></dt> 
<dd>Change the root directory to be the directory <i>filespec</i>.  </dd> 
<dt><i>close</i></dt> 
<dd>Close the currently opened filesystem.  </dd> 
<dt><i>controld dump</i></dt> 
<dd>Display information obtained from ocfs2_controld.  </dd> 
<dt><i>curdev</i></dt> 
<dd>Show the currently open device.  </dd> 
<dt><i>decode &lt;lockname&gt;</i></dt> 
<dd>Display the inode number encoded in the <i>lockname</i>.  </dd> 
<dt><i>dirblocks &lt;filespec&gt;</i></dt> 
<dd>Display the directory blocks associated with the given <i>filespec</i>.  </dd> 
<dt><i>dlm_locks [-f &lt;file&gt;] [-l] [&lt;lockname(s)&gt;]...</i></dt> 
<dd>Display the status of all lock resources in the <i>o2dlm</i> domain that the file system is a member of. This command expects the debugfs filesystem to be mounted as <i>mount -t debugfs debugfs /sys/kernel/debug</i>. Use <i>lockname(s)</i> to limit the output to the given lock resources, <i>-l</i> to include contents of the lock value block and <i>-f &lt;file&gt;</i> to specify a saved copy of /sys/kernel/debug/o2dlm/&lt;DOMAIN&gt;/locking_state.  </dd> 
<dt><i>dump [-p] filespec outfile</i></dt> 
<dd>Dump the contents of the inode <i>filespec</i> to the output file <i>outfile</i>. If the <i>-p</i> is given, set the owner, group, timestamps and permissions information on <i>outfile</i> to match those of <i>filespec</i>.  </dd> 
<dt><i>dx_dump filespec</i></dt> 
<dd>Display the indexed directory information for the given directory.  </dd> 
<dt><i>dx_leaf &lt;block#&gt;</i></dt> 
<dd>Display the contents of the given indexed directory leaf block.  </dd> 
<dt><i>dx_root &lt;block#&gt;</i></dt> 
<dd>Display the contents of the given indexed directory root block.  </dd> 
<dt><i>dx_space filespec</i></dt> 
<dd>Display the directory free space list.  </dd> 
<dt><i>encode filespec</i></dt> 
<dd>Display the lockname for the <i>filespec</i>.  </dd> 
<dt><i>extent &lt;block#&gt;</i></dt> 
<dd>Display the contents of the extent structure at <i>block#</i>.  </dd> 
<dt><i>findpath [&lt;lockname&gt;|&lt;inode#&gt;]</i></dt> 
<dd>Display the pathname for the inode specified by <i>lockname</i> or <i>inode#</i>. This command does not display all the hard-linked paths for the inode.  </dd> 
<dt><i>frag filespec</i></dt> 
<dd>Display the inode's number of extents to clusters ratio.  </dd> 
<dt><i>fs_locks [-f &lt;file&gt;] [-l] [-B] [&lt;lockname(s)&gt;]...</i></dt> 
<dd>Display the status of all locks known by the file system. This command expects the debugfs filesystem to be mounted as <i>mount -t debugfs debugfs /sys/kernel/debug</i>. Use <i>lockname(s)</i> to limit the output to the given lock resources, <i>-B</i> to limit the output to only the busy locks, <i>-l</i> to include contents of the lock value block and <i>-f &lt;file&gt;</i> to specify a saved copy of /sys/kernel/debug/ocfs2/&lt;UUID&gt;/locking_state.  </dd> 
<dt><i>gd_free_bits [-s]</i></dt> 
<dd>Display the contiguous free bits of group descriptor blocks which are managed by //global_bitmap. <i>-s</i> to record contiguous free bits in group descriptor block. The [-s] option requires debugfs.ocfs2 option <i>-w</i>.  </dd> 
<dt><i>group &lt;block#&gt;</i></dt> 
<dd>Display the contents of the group descriptor at <i>block#</i>.  </dd> 
<dt><i>grpextents &lt;block#&gt;</i></dt> 
<dd>Display free extents in the chain group.  </dd> 
<dt><i>hb</i></dt> 
<dd>Display the contents of the heartbeat system file.  </dd> 
<dt><i>help, ?</i></dt> 
<dd>Print the list of commands understood by <b>debugfs.ocfs2</b>.  </dd> 
<dt><i>icheck block# ...</i></dt> 
<dd>Display the inodes that use the one or more blocks specified on the command line. If the inode is a regular file, also display the corresponding logical block offset.  </dd> 
<dt><i>lcd directory</i></dt> 
<dd>Change the current working directory of the <b>debugfs.ocfs2</b> process to the <i>directory</i> on the native filesystem.  </dd> 
<dt><i>locate [&lt;lockname&gt;|&lt;inode#&gt;] ...</i></dt> 
<dd>Display all pathnames for the inode(s) specified by <i>lockname</i>s or <i>inode#</i>s.  </dd> 
<dt><i>logdump [-T] slot#</i></dt> 
<dd>Display the contents of the journal for slot <i>slot#</i>. Use <i>-T</i> to limit the output to just the summary of the inodes in the journal.  </dd> 
<dt><i>ls [-l] filespec</i></dt> 
<dd>Print the listing of the files in the directory <i>filespec</i>. The <i>-l</i> flag will list files in the long format.  </dd> 
<dt><i>net_stats [-f &lt;file&gt;] [interval [count]]</i></dt> 
<dd>Display the net statistics. This command expects the debugfs filesystem to be mounted at <i>/sys/kernel/debug</i>. The <i>interval</i> is in seconds. Use the <i>-f</i> parameter to specify a saved copy of /sys/kernel/debug/o2net/stats.  </dd> 
<dt><i>ncheck [&lt;lockname&gt;|&lt;inode#&gt;] ...</i></dt> 
<dd>See <i>locate</i>.  </dd> 
<dt><i>open device</i></dt> 
<dd>Open the filesystem on <i>device</i>.  </dd> 
<dt><i>quit, q</i></dt> 
<dd>Quit <b>debugfs.ocfs2</b>.  </dd> 
<dt><i>rdump [-v] filespec outdir</i></dt> 
<dd>Recursively dump directory <i>filespec</i> and all its contents (including regular files, symbolic links and other directories) into the <i>outdir</i> which should be an existing directory on the native filesystem.  </dd> 
<dt><i>refcount [-e] filespec</i></dt> 
<dd>Display the refcount block, and optionally its tree, of the specified inode.  </dd> 
<dt><i>slotmap</i></dt> 
<dd>Display the contents of the <i>slotmap</i> system file.  </dd> 
<dt><i>stat [-t|-T] filespec</i></dt> 
<dd>Display the contents of the inode structure for the <i>filespec</i>. The <i>-t</i> (&quot;traverse&quot;) option selects traversal of the inode's metadata. The extent tree, chain list, or other extra metadata will be dumped. This is the default. The <i>-T</i> option turns off traversal to reduce the I/O required when basic inode information is needed.  </dd> 
<dt><i>stat_sysdir</i></dt> 
<dd>Display the contents of all objects in the system directory.  </dd> 
<dt><i>stats [-h] [-s backup-number]</i></dt> 
<dd>Display the contents of the superblock. Use <i>-s</i> to display a specific backup superblock. Use <i>-h</i> to hide the inode.  </dd> 
<dt><i>xattr [-v] &lt;filespec&gt;</i></dt> 
<dd>Display extended attributes associated with the given <i>filespec</i>.  </dd>
</dl> <h2>ACKNOWLEDGEMENT</h2>
<p>This tool has been modelled after <b>debugfs</b>, a debugging tool for ext2.</p>
 <h2>SEE ALSO</h2>
<p><b>fsck.ocfs2(8)</b> <b>fsck.ocfs2.checks(8)</b> <b>mkfs.ocfs2(8)</b> <b>mount.ocfs2(8)</b> <b>mounted.ocfs2(8)</b> <b>o2cluster(8)</b> <b><a href="/docs/linux/man/8-o2image/">o2image</a>(8)</b> <b><a href="/docs/linux/man/1-o2info/">o2info</a>(1)</b> <b>ocfs2(7)</b> <b>tunefs.ocfs2(8)</b></p>
 <h2>AUTHOR</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2004, 2012 Oracle. All rights reserved.</p>
