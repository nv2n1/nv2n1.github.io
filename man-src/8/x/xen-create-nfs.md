---
title: "xen-create-nfs(8)"
name: "xen-create-nfs"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xen-create-nfs/"
description: "xen-create-nfs – Create a Xen configuration file for an NFS-root guest."
---

<p>xen-create-nfs – Create a Xen configuration file for an NFS-root guest.</p> <h2>SYNOPSIS</h2>
<pre><code>  xen-create-nfs [options]
  Help Options:
   --help     Show help information.
   --manual   Read the manual for this script.
   --version  Show the version information and exit.
   --verbose  Show diagnostic output.
  Networking Options:
   --broadcast  The broadcast address to use when configured with a static IP.
   --dhcp       Configure the guest to use DHCP for IP allocation.
   --gateway    The gateway address to use when configured with a static IP.
   --hostname   The hostname to configure for the guest.
   --ip         The IP address to use when configured with a static IP.
   --netmask    The netmask to use when configured with a static IP.
   --nameserver The nameserver to use when configured with a static IP.
  General options:
   --admins     Specify which users should be setup as xen-shell admins.
   --force      Force the overwriting of an existing configuration file.
   --initrd     Specify the initial ramdisk for the guest.
   --kernel     Specify the kernel to use for the guest.
   --memory     Specify the memory to allocate for this guest.
   --mac        Specify the MAC address to use for the guest.
   --template   Specify an alternative template file to use.
  NFS options:
   --nfs_server Specify the NFS server to mount the root partition from.
   --nfs_root   Specify the path, upon the NFS server, to mount.</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b> Show help information.</dt> 
 
<dt><b>--hostname</b> Specify the hostname to delete.</dt> 
 
<dt><b>--manual</b> Read the manual for this script.</dt> 
 
<dt><b>--version</b> Show the version number and exit.</dt> 

</dl> <h2>DESCRIPTION</h2>
<pre>  xen-create-nfs is a simple script which allows you to easily create
 a single configuration file for a Xen guest which will mount its remote
 filesystem over an NFS root.
  It doesn't create any images to use for local storage, and it doesn't
 support more than the minimal number of options to completement the
 existing xen-create-image script, however it is hopefully useful.
</pre> <h2>REFERENCE</h2>
<pre>  For more details on what you'll need to support NFS-root Xen guests
 the following article, written by the author, might be useful:
    https://debian-administration.org/articles/505
</pre> <h2>AUTHORS</h2>
<pre> Steve Kemp, https://steve.fi/
 Stéphane Jourdois
</pre> <h2>LICENSE</h2>
<p>Copyright (c) 2005-2009 by Steve Kemp, (c) 2010 by The Xen-Tools Development Team. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The LICENSE file contains the full text of the license.</p>
