---
title: "xfs_property(8)"
name: "xfs_property"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_property/"
description: "xfs_property – examine and edit properties about an XFS filesystem"
---

<p>xfs_property – examine and edit properties about an XFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_property target get name...
  
  xfs_property target list [ -v ]
  
  xfs_property target set name=value...
  
  xfs_property target remove name...
  
  xfs_property -V</code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_property</b> retrieves, lists, sets, or removes properties of an XFS filesystem. Filesystem properties are root-controlled attributes set on the root directory of the filesystem to enable the system administrator to coordinate with userspace programs.</p>
<p><i>target</i> is one of: the root directory of a mounted filesystem; a block device containing an XFS filesystem; or a regular file containing an XFS filesystem.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Print the version number and exits.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>get</b></dt> 
<dd><i>name</i>... Prints the values of the given filesystem properties.</dd> 
<dt><b>list</b></dt> 
<dd>Lists the names of all filesystem properties. If the <b>-v</b> flag is specified, prints the values as well.</dd> 
<dt><b>set</b></dt> 
<dd><i>name</i>=<i>value</i>... Sets the given filesystem properties to the specified values and prints what was set.</dd> 
<dt><b>remove</b></dt> 
<dd><i>name</i>... Unsets the given filesystem properties.  </dd>
</dl> <h2>FILESYSTEM PROPERTIES</h2>
<p>Known filesystem properties for XFS are:</p>
<p><i>autofsck</i> See <b>xfs_scrub</b>(8) for more information.</p>
