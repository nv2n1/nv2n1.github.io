---
title: "cloneToSda(8)"
name: "clonetosda"
section: "8"
letter: "c"
url: "/docs/linux/man/8-clonetosda/"
description: "cloneToSda – clone the Freeduc system from a live session to the machine's hard disk"
---

<p>cloneToSda – clone the Freeduc system from a live session to the machine's hard disk</p> <h2>SYNOPSIS</h2>
<pre><code>cloneToSda</code></pre><h2>DESCRIPTION</h2>
<p><b>cloneToSda</b> allows one to clone the core of a live Freeduc system to the local machine's hard disk. All data on the hard disk will be erased, four partitions will be created on the hard disk</p>
<p>/dev/sda1</p>
<p>The first partition (which weighs some gigabytes) contains a bootable iso-9660 filesystem, so the core of Freeduc is in read-only mode.</p>
<p>/dev/sda2</p>
<p>The second partition is a hidden NTFS partition, inside the iso-9660 partition, to feature iso-hybrid boot properties. This partition contains necessary files to boot in EFI mode.</p>
<p>/dev/sda3</p>
<p>A vestigial vfat partition. For pluggable disks, it does make sense to provide a vfat partition, which can contain files reachable from Windows and Mac machines. When the same system is used on a hard drive, allocating disk resource to this partition does not make sense.</p>
<p>/dev/sda4</p>
<p>This partition bears a EXT4 filesystem. It is called the &quot;persistence&quot; partition, and some of its directories are mounted in overlay mode: that means that every changes to the original system are written there.</p><p>If one erases the directory rw/ near the root of this partition, all persistence data are removed. One important file must be kept in its root directory: &quot;persistence.conf&quot; defines how overlays are mounted. By default, this file defines one single overlay for all the system.</p> <h2>AUTHOR</h2>
<p><b>Georges Khaznadar</b> &lt;georgesk@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 georgesk <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
