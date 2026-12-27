---
title: "vdevprops(7)"
name: "vdevprops"
section: "7"
letter: "v"
url: "/docs/linux/man/7-vdevprops/"
description: "vdevprops – native and user-defined properties of ZFS vdevs"
---

<p><code>vdevprops</code> – native and user-defined properties of ZFS vdevs</p> <h2>DESCRIPTION</h2>
<p>Properties are divided into two types, native properties and user-defined (or &quot;user&quot;) properties. Native properties either export internal statistics or control ZFS behavior. In addition, native properties are either editable or read-only. User properties have no effect on ZFS behavior, but you can use them to annotate vdevs in a way that is meaningful in your environment. For more information about user properties, see the User Properties section, below.</p> <h3>Native Properties</h3>
<p>Every vdev has a set of properties that export statistics about the vdev as well as control various behaviors. Properties are not inherited from top-level vdevs, with the exception of checksum_n, checksum_t, io_n, io_t, slow_io_events, slow_io_n, and slow_io_t.</p>
<p>The values of numeric properties can be specified using human-readable suffixes (for example, <b>k</b>, <b>KB</b>, <b>M</b>, <b>Gb</b>, and so forth, up to <b>Z</b> for zettabyte). The following are all valid (and equal) specifications: <code>1536M</code>, <code>1.5g</code>, <code>1.50GB</code>.</p>
<p>The values of non-numeric properties are case sensitive and must be lowercase.</p>
<p>The following native properties consist of read-only statistics about the vdev. These properties can not be changed.</p>
<dl> 
<dt><b>capacity</b></dt> 
<dd>Percentage of vdev space used</dd> 
<dt><b>state</b></dt> 
<dd>state of this vdev such as online, faulted, or offline</dd> 
<dt><b>guid</b></dt> 
<dd>globally unique id of this vdev</dd> 
<dt><b>asize</b></dt> 
<dd>The allocatable size of this vdev</dd> 
<dt><b>psize</b></dt> 
<dd>The physical size of this vdev</dd> 
<dt><b>ashift</b></dt> 
<dd>The physical sector size of this vdev expressed as the power of two</dd> 
<dt><b>size</b></dt> 
<dd>The total size of this vdev</dd> 
<dt><b>free</b></dt> 
<dd>The amount of remaining free space on this vdev</dd> 
<dt><b>allocated</b></dt> 
<dd>The amount of allocated space on this vdev</dd> 
<dt><b>expandsize</b></dt> 
<dd>How much this vdev can expand by</dd> 
<dt><b>fragmentation</b></dt> 
<dd>Percent of fragmentation in this vdev</dd> 
<dt><b>parity</b></dt> 
<dd>The level of parity for this vdev</dd> 
<dt><b>devid</b></dt> 
<dd>The device id for this vdev</dd> 
<dt><b>physpath</b></dt> 
<dd>The physical path to the device</dd> 
<dt><b>encpath</b></dt> 
<dd>The enclosure path to the device</dd> 
<dt><b>fru</b></dt> 
<dd>Field Replaceable Unit, usually a model number</dd> 
<dt><b>parent</b></dt> 
<dd>Parent of this vdev</dd> 
<dt><b>children</b></dt> 
<dd>Comma separated list of children of this vdev</dd> 
<dt><b>numchildren</b></dt> 
<dd>The number of children belonging to this vdev</dd> 
<dt><b>read_errors</b>, <b>write_errors</b>, <b>checksum_errors</b>, <b>initialize_errors</b>, <b>trim_errors</b></dt> 
<dd>The number of errors of each type encountered by this vdev</dd> 
<dt><b>slow_ios</b></dt> 
<dd>This indicates the number of slow I/O operations encountered by this vdev. A slow I/O is defined as an operation that did not complete within the <b>zio_slow_io_ms</b> threshold in milliseconds (<b>30000</b> by default). For <b>RAIDZ</b> and <b>DRAID</b> configurations, this value also represents the number of times the vdev was identified as an outlier and excluded from participating in read I/O operations.</dd> 
<dt><b>null_ops</b>, <b>read_ops</b>, <b>write_ops</b>, <b>free_ops</b>, <b>claim_ops</b>, <b>trim_ops</b></dt> 
<dd>The number of I/O operations of each type performed by this vdev</dd> 
<dt><b>null_bytes</b>, <b>read_bytes</b>, <b>write_bytes</b>, <b>free_bytes</b>, <b>claim_bytes</b>, <b>trim_bytes</b></dt> 
<dd>The cumulative size of all operations of each type performed by this vdev</dd> 
<dt><b>removing</b></dt> 
<dd>If this device is currently being removed from the pool</dd> 
<dt><b>trim_support</b></dt> 
<dd>Indicates if a leaf device supports trim operations.</dd>
</dl>
<p>The following native properties can be used to change the behavior of a vdev.</p>
<dl> 
<dt><b>checksum_n</b>, <b>checksum_t</b>, <b>io_n</b>, <b>io_t</b>, <b>slow_io_n</b>, <b>slow_io_t</b></dt> 
<dd>Tune the fault management daemon by specifying checksum/io thresholds of &lt;N&gt; errors in &lt;T&gt; seconds, respectively. These properties can be set on leaf and top-level vdevs. When the property is set on the leaf and top-level vdev, the value of the leaf vdev will be used. If the property is only set on the top-level vdev, this value will be used. The value of these properties do not persist across vdev replacement. For this reason, it is advisable to set the property on the top-level vdev - not on the leaf vdev itself. The default values for <b>OpenZFS on Linux</b> are 10 errors in 600 seconds. For <b>OpenZFS on FreeBSD</b> defaults see zfsd(8). The</dd> 
<dt><b>slow_io_events</b></dt> 
<dd>property controls whether slow I/O events are generated. Even when disabled, slow I/Os will be included in the <code>zpool</code> <code>status</code> <code>-s</code> output.</dd> 
<dt><b>comment</b></dt> 
<dd>A text comment up to 8192 characters long</dd> 
<dt><b>bootsize</b></dt> 
<dd>The amount of space to reserve for the EFI system partition</dd> 
<dt><b>failfast</b></dt> 
<dd>If this device should propagate BIO errors back to ZFS, used to disable failfast.</dd> 
<dt><b>sit_out</b></dt> 
<dd>Only valid for <b>RAIDZ</b> and <b>DRAID</b> vdevs. True when a slow disk outlier was detected and the vdev is currently in a sit out state. This property can be manually set to cause vdevs to sit out. It will also be automatically set by the <b>autosit</b> logic if that is enabled. While sitting out, the vdev will not participate in normal reads, instead its data will be reconstructed as needed from parity.</dd> 
<dt><b>autosit</b></dt> 
<dd>Only valid for <b>RAIDZ</b> and <b>DRAID</b> vdevs. If set, this enables the kernel-level slow disk detection logic. This logic automatically causes any vdevs that are significant negative performance outliers to sit out, as described in the <b>sit_out</b> property.</dd> 
<dt><b>path</b></dt> 
<dd>The path to the device for this vdev</dd> 
<dt><b>allocating</b></dt> 
<dd>If this device should perform new allocations, used to disable a device when it is scheduled for later removal. See zpool-remove(8).</dd>
</dl> <h3>User Properties</h3>
<p>In addition to the standard native properties, ZFS supports arbitrary user properties. User properties have no effect on ZFS behavior, but applications or administrators can use them to annotate vdevs.</p>
<p>User property names must contain a colon (&quot;<b>:</b>&quot;) character to distinguish them from native properties. They may contain lowercase letters, numbers, and the following punctuation characters: colon (&quot;<b>:</b>&quot;), dash (&quot;<b>-</b>&quot;), period (&quot;<b>.</b>&quot;), and underscore (&quot;<b>_</b>&quot;). The expected convention is that the property name is divided into two portions such as <var>module</var>:<var>property</var>, but this namespace is not enforced by ZFS. User property names can be at most 256 characters, and cannot begin with a dash (&quot;<b>-</b>&quot;).</p>
<p>When making programmatic use of user properties, it is strongly suggested to use a reversed DNS domain name for the <var>module</var> component of property names to reduce the chance that two independently-developed packages use the same property name for different purposes.</p>
<p>The values of user properties are arbitrary strings and are never validated. Use the <code>zpool</code> <code>set</code> command with a blank value to clear a user property. Property values are limited to 8192 bytes.</p> <h2>SEE ALSO</h2>
<p>zpoolprops(7), zpool-set(8)</p>
