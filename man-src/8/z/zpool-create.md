---
title: "zpool-create(8)"
name: "zpool-create"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zpool-create/"
description: "zpool-create – create ZFS storage pool"
---

<p><code>zpool-create</code> – create ZFS storage pool</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>zpool</code></td> <td><code>create</code> [<code>-dfn</code>] [<code>-m</code> <var>mountpoint</var>] [<code>-o</code> <var>property</var>=<var>value</var>]… [<code>-o</code> <b>feature@</b><var>feature</var>=<var>value</var>] [<code>-o</code> <var>compatibility</var>=<b>off</b>|<b>legacy</b>|<var>file</var>[,<var>file</var>]…] [<code>-O</code> <var>file-system-property</var>=<var>value</var>]… [<code>-R</code> <var>root</var>] [<code>-t</code> <var>tname</var>] <var>pool</var> <var>vdev</var>…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Creates a new storage pool containing the virtual devices specified on the command line. The pool name must begin with a letter, and can only contain alphanumeric characters as well as the underscore (&quot;<b>_</b>&quot;), dash (&quot;<b>-</b>&quot;), colon (&quot;<b>:</b>&quot;), space (&quot;<b> </b>&quot;), and period (&quot;<b>.</b>&quot;). The pool names <b>mirror</b>, <b>raidz</b>, <b>draid</b>, <b>spare</b> and <b>log</b> are reserved, as are names beginning with <b>mirror</b>, <b>raidz</b>, <b>draid</b>, and <b>spare</b>. The <var>vdev</var> specification is described in the Virtual Devices section of zpoolconcepts(7).</p>
<p>The command attempts to verify that each device specified is accessible and not currently in use by another subsystem. However this check is not robust enough to detect simultaneous attempts to use a new device in different pools, even if <b>multihost</b>= <b>enabled</b>. The administrator must ensure that simultaneous invocations of any combination of <code>zpool</code> <code>replace</code>, <code>zpool</code> <code>create</code>, <code>zpool</code> <code>add</code>, or <code>zpool</code> <code>labelclear</code> do not refer to the same device. Using the same device in two pools will result in pool corruption.</p>
<p>There are some uses, such as being currently mounted, or specified as the dedicated dump device, that prevents a device from ever being used by ZFS. Other uses, such as having a preexisting UFS file system, can be overridden with <code>-f</code>.</p>
<p>The command also checks that the replication strategy for the pool is consistent. An attempt to combine redundant and non-redundant storage in a single pool, or to mix disks and files, results in an error unless <code>-f</code> is specified. The use of differently-sized devices within a single raidz or mirror group is also flagged as an error unless <code>-f</code> is specified.</p>
<p>Unless the <code>-R</code> option is specified, the default mount point is /<var>pool</var>. The mount point must not exist or must be empty, or else the root dataset will not be able to be be mounted. This can be overridden with the <code>-m</code> option.</p>
<p>By default all supported features are enabled on the new pool. The <code>-d</code> option and the <code>-o</code> <var>compatibility</var> property (e.g <code>-o</code> <b>compatibility</b>=<var>2020</var>) can be used to restrict the features that are enabled, so that the pool can be imported on other releases of ZFS.</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Do not enable any features on the new pool. Individual features can be enabled by setting their corresponding properties to <b>enabled</b> with <code>-o</code>. See zpool-features(7) for details about feature properties.</dd> 
<dt><code>-f</code></dt> 
<dd>Forces use of <var>vdev</var>s, even if they appear in use or specify a conflicting replication level. Not all devices can be overridden in this manner.</dd> 
<dt><code>-m</code> <var>mountpoint</var></dt> 
<dd>Sets the mount point for the root dataset. The default mount point is /pool or altroot/pool if <b>altroot</b> is specified. The mount point must be an absolute path, <b>legacy</b>, or <b>none</b>. For more information on dataset mount points, see zfsprops(7).</dd> 
<dt><code>-n</code></dt> 
<dd>Displays the configuration that would be used without actually creating the pool. The actual pool creation can still fail due to insufficient privileges or device sharing.</dd> 
<dt><code>-o</code> <var>property</var>=<var>value</var></dt> 
<dd>Sets the given pool properties. See zpoolprops(7) for a list of valid properties that can be set.</dd> 
<dt><code>-o</code> <var>compatibility</var>=<b>off</b>|<b>legacy</b>|<var>file</var>[,<var>file</var>]…</dt> 
<dd>Specifies compatibility feature sets. See zpool-features(7) for more information about compatibility feature sets.</dd> 
<dt><code>-o</code> <b>feature@</b><var>feature</var>=<var>value</var></dt> 
<dd>Sets the given pool feature. See the zpool-features(7) section for a list of valid features that can be set. Value can be either disabled or enabled.</dd> 
<dt><code>-O</code> <var>file-system-property</var>=<var>value</var></dt> 
<dd>Sets the given file system properties in the root file system of the pool. See zfsprops(7) for a list of valid properties that can be set.</dd> 
<dt><code>-R</code> <var>root</var></dt> 
<dd>Equivalent to <code>-o</code> <b>cachefile</b>=<b>none</b> <code>-o</code> <b>altroot</b>=<var>root</var></dd> 
<dt><code>-t</code> <var>tname</var></dt> 
<dd>Sets the in-core pool name to <var>tname</var> while the on-disk name will be the name specified as <var>pool</var>. This will set the default of the <b>cachefile</b> property to <b>none</b>. This is intended to handle name space collisions when creating pools for other systems, such as virtual machines or physical machines whose pools live on network block devices.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Example 1: Creating a RAID-Z Storage Pool</h3>
<p>The following command creates a pool with a single raidz root vdev that consists of six disks:</p>
<p><code># <code>zpool</code> <code>create</code> <var>tank</var> <b>raidz</b> sda sdb sdc sdd sde sdf</code></p> <h3>Example 2: Creating a Mirrored Storage Pool</h3>
<p>The following command creates a pool with two mirrors, where each mirror contains two disks:</p>
<p><code># <code>zpool</code> <code>create</code> <var>tank</var> <b>mirror</b> sda sdb <b>mirror</b> sdc sdd</code></p> <h3>Example 3: Creating a ZFS Storage Pool by Using Partitions</h3>
<p>The following command creates a non-redundant pool using two disk partitions:</p>
<p><code># <code>zpool</code> <code>create</code> <var>tank</var> sda1 sdb2</code></p> <h3>Example 4: Creating a ZFS Storage Pool by Using Files</h3>
<p>The following command creates a non-redundant pool using files. While not recommended, a pool based on files can be useful for experimental purposes.</p>
<p><code># <code>zpool</code> <code>create</code> <var>tank</var> /path/to/file/a /path/to/file/b</code></p> <h3>Example 5: Managing Hot Spares</h3>
<p>The following command creates a new pool with an available hot spare:</p>
<p><code># <code>zpool</code> <code>create</code> <var>tank</var> <b>mirror</b> sda sdb <b>spare</b> sdc</code></p> <h3>Example 6: Creating a ZFS Pool with Mirrored Separate Intent Logs</h3>
<p>The following command creates a ZFS storage pool consisting of two, two-way mirrors and mirrored log devices:</p>
<p><code># <code>zpool</code> <code>create</code> <var>pool</var> <b>mirror</b> sda sdb <b>mirror</b> sdc sdd <b>log mirror</b> sde sdf</code></p> <h2>SEE ALSO</h2>
<p>zpool-destroy(8), zpool-export(8), zpool-import(8)</p>
