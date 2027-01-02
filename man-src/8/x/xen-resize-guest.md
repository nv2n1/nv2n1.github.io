---
title: "xen-resize-guest(8)"
name: "xen-resize-guest"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xen-resize-guest/"
description: "xen-resize-guest – Resize a loopback or LVM based xen guest."
---

<p>xen-resize-guest – Resize a loopback or LVM based xen guest.</p> <h2>SYNOPSIS</h2>
<pre><code>  xen-resize-guest [options]
  Help Options:
   --help     Show help information.
   --manual   Read the manual for this script.
   --version  Show the version information and exit.
   --verbose  Show diagnostic output.
  General Options:
   --add      Specify the amount of space to add, e.g. --add=1gb
   --dir      Specify the path to the loopback image root.
   --force    Force the resize to happen without a last-chance delay.
   --hostname Specify the hostname of the guest to resize.</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--add</b> Specify the amount of storage to add to the primary disk.</dt> 
 
<dt><b>--dir</b> Specify the directory where the loopback files are based.</dt> 
 
<dt><b>--force</b> Don't pause for 10 seconds prior to commencing.</dt> 
 
<dt><b>--help</b> Show help information.</dt> 
 
<dt><b>--hostname</b> Specify the hostname to delete.</dt> 
 
<dt><b>--lvm</b> Specify the volume group to use.</dt> 
 
<dt><b>--manual</b> Read the manual for this script.</dt> 
 
<dt><b>--version</b> Show the version number and exit.</dt> 

</dl> <h2>DESCRIPTION</h2>
<pre>  This tool will ease the resizing of Xen guests, whether they are based
 upon loopback files or LVM partitions.
  Whilst the process of resizing a guest is pretty simple it can be fiddly
 to do the steps correctly in the right order:
</pre>
<p>1. Shutdown the guest. 2. Unmount the volume, if it is mounted. 3. Add to the space. 4. Check the filesystem. 5. Resize the filesystem. 6. Restart the guest.</p>

<pre>  More than once I've heard of users making mistakes and breaking their
 filesystems; hence this tool.
</pre> <h2>AUTHORS</h2>
<pre> Steve Kemp, https://steve.fi/
 Axel Beckert, https://axel.beckert.ch/
</pre> <h2>LICENSE</h2>
<p>Copyright (c) 2005-2009 by Steve Kemp, (c) 2010 by The Xen-Tools Development Team. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The LICENSE file contains the full text of the license.</p>
