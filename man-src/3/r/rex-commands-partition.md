---
title: "Rex::Commands::Partition(3)"
name: "rex-commands-partition"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-partition/"
description: "Rex::Commands::Partition – Partition module"
---

<p>Rex::Commands::Partition – Partition module</p> <h2>DESCRIPTION</h2>
<p>With this Module you can partition your harddrive.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Partition;</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>clearpart($drive)</h3>
<p>Clear partitions on drive `sda`:</p>

<pre> clearpart &quot;sda&quot;;
</pre>
<p>Create a new GPT disk label (partition table) on drive `sda`:</p>

<pre> clearpart &quot;sda&quot;,
  initialize =&gt; &quot;gpt&quot;;
</pre>
<p>If GPT initialization is requested, the `bios_boot` option (default: TRUE) can also be set to TRUE or FALSE to control creation of a BIOS boot partition:</p>

<pre> clearpart &quot;sda&quot;,
  initialize =&gt; &quot;gpt&quot;,
  bios_boot =&gt; FALSE;
</pre> <h3>partition($mountpoint, %option)</h3>
<p>Create a partition with the specified parameters:</p>
<dl> 
<dt>ondisk</dt> 
<dd>The disk to be partitioned. Mandatory.</dd> 
<dt>size</dt> 
<dd>Desired size of the partition in MB. It is mandatory to pass either a &quot;size&quot; or a &quot;grow&quot; parameter (but not both).</dd> 
<dt>grow</dt> 
<dd>If &quot;TRUE&quot;, then the partition will take up all the available space on the disk. It is mandatory to pass either a &quot;grow&quot; or a &quot;size&quot; parameter (but not both).</dd> 
<dt>type</dt> 
<dd>Partition type to be passed to &quot;parted&quot;'s &quot;mkpart&quot; command. Optional, defaults to &quot;primary&quot;.</dd> 
<dt>boot</dt> 
<dd>Sets boot flag on the partition if &quot;TRUE&quot;. Optional, no boot flag is set by default.</dd> 
<dt>fstype</dt> 
<dd>Create a filesystem after creating the partition. Optional, no filesystem is created by default.</dd> 
<dt>label</dt> 
<dd>Label to be used with the filesystem. Optional, defaults to no label.</dd> 
<dt>mount</dt> 
<dd>If &quot;TRUE&quot;, try to mount the partition after creating it. Optional, no mount is attempted by default.</dd> 
<dt>mount_persistent</dt> 
<dd>If &quot;TRUE&quot;, try to mount the partition after creating it, and also register it in &quot;/etc/fstab&quot;. Optional, no mount or &quot;/etc/fstab&quot; manipulation is attempted by default.</dd> 
<dt>vg</dt> 
<dd>Creates an LVM PV, then creates the specified LVM VG (or extends it, if the VG already exists). Needs &quot;ondisk&quot;.</dd>
</dl>
<p>Examples:</p>

<pre> partition &quot;/&quot;,
   fstype =&gt; &quot;ext3&quot;,
   size   =&gt; 15000,
   ondisk =&gt; &quot;sda&quot;,
   type   =&gt; &quot;primary&quot;;
 partition &quot;none&quot;,
   type   =&gt; &quot;extended&quot;,
   ondisk =&gt; &quot;sda&quot;,
   grow   =&gt; 1,
   mount  =&gt; TRUE,
 partition &quot;swap&quot;,
   fstype =&gt; &quot;swap&quot;,
   type   =&gt; &quot;logical&quot;,
   ondisk =&gt; &quot;sda&quot;,
   size   =&gt; 8000;
 partition &quot;/&quot;,
   fstype =&gt; &quot;ext3&quot;,
   size   =&gt; 10000,
   ondisk =&gt; &quot;sda&quot;,
   vg     =&gt; &quot;vg0&quot;;
</pre>
