---
title: "gfs2_mkfs(8)"
name: "gfs2_mkfs"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfs2_mkfs/"
description: "mkfs.gfs2 – create a gfs2 filesystem"
---

<p>mkfs.gfs2 – create a gfs2 filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>mkfs.gfs2 [options] device [block-count]</code></pre><h2>DESCRIPTION</h2>
<p>mkfs.gfs2 is used to create a gfs2 file system.</p>
 <h2>OPTIONS</h2>
<p>The default values of the following options have been chosen for best results. In most cases, there should be no need to choose different values. The exceptions to this are the number of journals (<b>-j</b>) and the lock table (<b>-t</b>), as these options will be specific to your cluster.</p>
<dl> 
<dt><b>-b</b> <i>bytes</i></dt> 
<dd>Set the filesystem block size to <i>bytes</i> which must be a power of two. The minimum block size is 512 and the block size cannot exceed the machine's memory page size, which on most architectures is 4096 bytes. The default block size is 4096 bytes.</dd> 
<dt><b>-c</b> <i>megabytes</i></dt> 
<dd>Initial size of each journal's quota change file. The default is 1MB.</dd> 
<dt><b>-D</b></dt> 
<dd>Enable debugging output.</dd> 
<dt><b>-h</b></dt> 
<dd>Print out a help message describing the available options, then exit.</dd> 
<dt><b>-J</b> <i>megabytes</i></dt> 
<dd>The size of each journal. The minimum size is 8 megabytes and the maximum is 1024. If this is not specified, a value based on a sensible proportion of the file system will be chosen.</dd> 
<dt><b>-j</b> <i>journals</i></dt> 
<dd>The number of journals for mkfs.gfs2 to create. At least one journal is required for each machine that will mount the filesystem concurrently. If this option is not specified, only one journal will be created. This number may be used as an indicator of the number of nodes in the cluster in order to optimize the layout of the filesystem. As such, it is best to set this option with the maximum number of mounters in mind than to add more journals later.</dd> 
<dt><b>-K</b></dt> 
<dd>Do not attempt to discard the block device contents. Issuing discards to the device allows some solid state devices and sparse or thin-provisioned storage devices to optimise free space. Other devices may emulate this behaviour by zeroing the device contents, which can be a slow process.</dd> 
<dt><b>-O</b></dt> 
<dd>Override. This option prevents mkfs.gfs2 from asking for confirmation before writing the filesystem.</dd> 
<dt><b>-o</b></dt> 
<dd>Specify extended options. Multiple options can be separated by commas. Valid extended options are:</dd>
</dl> <dl> 
<dt><b>help</b></dt> 
<dd>Display an extended options help summary, then exit.</dd> 
<dt><b>sunit=</b><i>bytes</i></dt> 
<dd>This is used to specify the stripe unit for a RAID device or striped logical volume. This option ensures that resource groups will be stripe unit aligned and overrides the stripe unit value obtained by probing the device. This value must be a multiple of the file system block size and must be specified with the <i>swidth</i> option.</dd> 
<dt><b>swidth=</b><i>bytes</i></dt> 
<dd>This is used to specify the stripe width for a RAID device or striped logical volume. This option ensures that resource groups will be stripe aligned and overrides the stripe width value obtained by probing the device. This value must be a multiple of the <i>sunit</i> option and must also be specified with it.</dd> 
<dt><b>align=</b><i>[0|1]</i></dt> 
<dd>Disable or enable the alignment of resource groups. The default behaviour is to align resource groups to the stripe width and stripe unit values obtained from probing the device or specified with the <i>swidth</i> and <i>sunit</i> extended options.</dd> 
<dt><b>format=</b><i>&lt;number&gt;</i></dt> 
<dd>Set the filesystem format version. Testing only.</dd>
</dl> <dl> 
<dt><b>-p</b> <i>protocol</i></dt> 
<dd>Specify the locking protocol to use when no locking protocol is specified at mount time. Valid locking protocols are:</dd>
</dl> <dl> 
<dt><b>lock_dlm</b></dt> 
<dd>This is the default. It enables DLM-based locking for use in shared storage configurations.</dd> 
<dt><b>lock_nolock</b></dt> 
<dd>This enables single-node locking</dd>
</dl> <dl> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Do not print anything.</dd> 
<dt><b>-r</b> <i>megabytes</i></dt> 
<dd>mkfs.gfs2 will try to make resource groups approximately this large. The minimum resource group size is 32 MB and the maximum is 2048 MB. A large resource group size may increase performance on very large file systems. If not specified, mkfs.gfs2 will choose the resource group size based on the size and alignment characteristics of the target device.</dd> 
<dt><b>-t</b> <i>clustername:lockspace</i></dt> 
<dd>The &quot;lock table&quot; pair used to uniquely identify this filesystem in a cluster. The cluster name segment (maximum 32 characters) must match the name given to your cluster in its configuration; only members of this cluster are permitted to use this file system. The lockspace segment (maximum 30 characters) is a unique file system name used to distinguish this gfs2 file system. Valid <i>clustername</i>s and <i>lockspace</i>s may only contain alphanumeric characters, hyphens (-) and underscores (_).</dd> 
<dt><b>-U</b> <i>UUID</i></dt> 
<dd>Specify the filesystem UUID. The argument must be string of hexadecimal digits separated by hyphens, of the form &quot;1b4e28ba-2fa1-11d2-883f-b9a761bde3fb&quot;. If this option is omitted, the filesystem's UUID is randomly generated. Note that no attempt is made to prevent UUID clashes between filesystems.</dd> 
<dt><b>-V</b></dt> 
<dd>Print program version information, then exit.</dd> 
<dt><i>block-count</i></dt> 
<dd>Use <i>block-count</i> as the size of the filesystem instead of using the whole device. <i>block-count</i> is specified as a number of filesystem blocks.</dd>
</dl> <h2>EXAMPLE</h2> <pre># mkfs.gfs2 -t mycluster:mygfs2 -p lock_dlm -j 2 /dev/vg0/lv_gfs2</pre>
<pre>This will create a gfs2 filesystem on the block device /dev/vg0/lv_gfs2.  It
will belong to a cluster named &quot;mycluster&quot; and use the &quot;mygfs2&quot; lock space.  It
will use DLM for locking and create journals for a two-node cluster.</pre>
<pre># mkfs.gfs2 -t mycluster:mygfs2 -p lock_nolock -j 3 /dev/vg0/lv_gfs2</pre>
<pre>This will create a filesystem on the block device /dev/vg0/lv_gfs2.  It
will belong to a cluster named &quot;mycluster&quot; and use the &quot;mygfs2&quot; lockspace, but
it will have no cluster locking by default as lock_nolock is used.  It will
have journals for a three-node cluster.</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-gfs2/">gfs2</a></b>(5), <b><a href="/docs/linux/man/8-gfs2_jadd/">gfs2_jadd</a></b>(8), <b><a href="/docs/linux/man/8-gfs2_grow/">gfs2_grow</a></b>(8)</p>
