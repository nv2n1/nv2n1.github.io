---
title: "zfs-create(8)"
name: "zfs-create"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zfs-create/"
description: "zfs-create – create ZFS dataset"
---

<p><code>zfs-create</code> – create ZFS dataset</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zfs</code></td> <td><code>create</code> [<code>-Pnpuv</code>] [<code>-o</code> <var>property</var>=<var>value</var>]… <var>filesystem</var></td> </tr>
</table><table> <tr> <td><code>zfs</code></td> <td><code>create</code> [<code>-ps</code>] [<code>-b</code> <var>blocksize</var>] [<code>-o</code> <var>property</var>=<var>value</var>]… <code>-V</code> <var>size</var> <var>volume</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<dl> 
<dt><code>zfs</code> <code>create</code> [<code>-Pnpuv</code>] [<code>-o</code> <var>property</var>=<var>value</var>]… <var>filesystem</var></dt> 
<dd>Creates a new ZFS file system. The file system is automatically mounted according to the <b>mountpoint</b> property inherited from the parent, unless the <code>-u</code> option is used. <dl> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the specified property as if the command <code>zfs</code> <code>set</code> <var>property</var>=<var>value</var> was invoked at the same time the dataset was created. Any editable ZFS property can also be set at creation time. Multiple <code>-o</code> options can be specified. An error results if the same property is specified in multiple <code>-o</code> options.</dd> 
<dt><code>-p</code></dt> 
<dd>Creates all the non-existing parent datasets. Datasets created in this manner are automatically mounted according to the <b>mountpoint</b> property inherited from their parent. Any property specified on the command line using the <code>-o</code> option is ignored. If the target filesystem already exists, the operation completes successfully.</dd> 
<dt><code>-n</code></dt> 
<dd>Do a dry-run (&quot;No-op&quot;) creation. No datasets will be created. This is useful in conjunction with the <code>-v</code> or <code>-P</code> flags to validate properties that are passed via <code>-o</code> options and those implied by other options. The actual dataset creation can still fail due to insufficient privileges or available capacity.</dd> 
<dt><code>-P</code></dt> 
<dd>Print machine-parsable verbose information about the created dataset. Each line of output contains a key and one or two values, all separated by tabs. The <b>create_ancestors</b> and <b>create</b> keys have <i>filesystem</i> as their only value. The <b>create_ancestors</b> key only appears if the <code>-p</code> option is used. The <b>property</b> key has two values, a property name that property's value. The <b>property</b> key may appear zero or more times, once for each property that will be set local to <i>filesystem</i> due to the use of the <code>-o</code> option.</dd> 
<dt><code>-u</code></dt> 
<dd>Do not mount the newly created file system.</dd> 
<dt><code>-v</code></dt> 
<dd>Print verbose information about the created dataset.</dd> </dl> </dd> 
<dt><code>zfs</code> <code>create</code> [<code>-ps</code>] [<code>-b</code> <var>blocksize</var>] [<code>-o</code> <var>property</var>=<var>value</var>]… <code>-V</code> <var>size</var> <var>volume</var></dt> 
<dd>Creates a volume of the given size. The volume is exported as a block device in /dev/zvol/path, where <i>path</i> is the name of the volume in the ZFS namespace. The size represents the logical size as exported by the device. By default, a reservation of equal size is created. <p><var>size</var> is automatically rounded up to the nearest multiple of the <b>blocksize</b>.</p> <dl> 
<dt><code>-b</code> <var>blocksize</var></dt> 
<dd>Equivalent to <code>-o</code> <b>volblocksize</b>=<var>blocksize</var>. If this option is specified in conjunction with <code>-o</code> <b>volblocksize</b>, the resulting behavior is undefined.</dd> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the specified property as if the <code>zfs</code> <code>set</code> <var>property</var>=<var>value</var> command was invoked at the same time the dataset was created. Any editable ZFS property can also be set at creation time. Multiple <code>-o</code> options can be specified. An error results if the same property is specified in multiple <code>-o</code> options.</dd> 
<dt><code>-p</code></dt> 
<dd>Creates all the non-existing parent datasets. Datasets created in this manner are automatically mounted according to the <b>mountpoint</b> property inherited from their parent. Any property specified on the command line using the <code>-o</code> option is ignored. If the target filesystem already exists, the operation completes successfully.</dd> 
<dt><code>-s</code></dt> 
<dd>Creates a sparse volume with no reservation. See <b>volsize</b> in the <i>Native Properties</i> section of zfsprops(7) for more information about sparse volumes.</dd> 
<dt><code>-n</code></dt> 
<dd>Do a dry-run (&quot;No-op&quot;) creation. No datasets will be created. This is useful in conjunction with the <code>-v</code> or <code>-P</code> flags to validate properties that are passed via <code>-o</code> options and those implied by other options. The actual dataset creation can still fail due to insufficient privileges or available capacity.</dd> 
<dt><code>-P</code></dt> 
<dd>Print machine-parsable verbose information about the created dataset. Each line of output contains a key and one or two values, all separated by tabs. The <b>create_ancestors</b> and <b>create</b> keys have <i>volume</i> as their only value. The <b>create_ancestors</b> key only appears if the <code>-p</code> option is used. The <b>property</b> key has two values, a property name that property's value. The <b>property</b> key may appear zero or more times, once for each property that will be set local to <i>volume</i> due to the use of the <code>-b</code> or <code>-o</code> options, as well as <b>refreservation</b> if the volume is not sparse.</dd> 
<dt><code>-v</code></dt> 
<dd>Print verbose information about the created dataset.</dd> </dl> </dd>
</dl> <h3>ZFS for Swap</h3>
<p>Swapping to a ZFS volume is prone to deadlock and not recommended. See OpenZFS FAQ.</p>
<p>Swapping to a file on a ZFS filesystem is not supported.</p> <h2>EXAMPLES</h2> <h3>Example 1: Creating a ZFS File System Hierarchy</h3>
<p>The following commands create a file system named <var>pool/home</var> and a file system named <var>pool/home/bob</var>. The mount point /export/home is set for the parent file system, and is automatically inherited by the child file system.</p>
<p><code># <code>zfs</code> <code>create</code> <var>pool/home</var></code></p>
<p><code># <code>zfs</code> <code>set</code> <b>mountpoint</b>=<var>/export/home pool/home</var></code></p>
<p><code># <code>zfs</code> <code>create</code> <var>pool/home/bob</var></code></p> <h3>Example 2: Promoting a ZFS Clone</h3>
<p>The following commands illustrate how to test out changes to a file system, and then replace the original file system with the changed one, using clones, clone promotion, and renaming:</p> <pre># <code>zfs</code> <code>create</code> <var>pool/project/production</var>
  populate /pool/project/production with data
# <code>zfs</code> <code>snapshot</code> <var>pool/project/production</var>@<var>today</var>
# <code>zfs</code> <code>clone</code> <var>pool/project/production@today pool/project/beta</var>
  make changes to /pool/project/beta and test them
# <code>zfs</code> <code>promote</code> <var>pool/project/beta</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/production pool/project/legacy</var>
# <code>zfs</code> <code>rename</code> <var>pool/project/beta pool/project/production</var>
  once the legacy version is no longer needed, it can be destroyed
# <code>zfs</code> <code>destroy</code> <var>pool/project/legacy</var></pre> <h2>SEE ALSO</h2>
<p>zfs-destroy(8), zfs-list(8), zpool-create(8)</p>
