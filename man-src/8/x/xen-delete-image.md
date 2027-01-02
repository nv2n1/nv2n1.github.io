---
title: "xen-delete-image(8)"
name: "xen-delete-image"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xen-delete-image/"
description: "xen-delete-image – Delete previously created Xen instances."
---

<p>xen-delete-image – Delete previously created Xen instances.</p> <h2>SYNOPSIS</h2>
<pre><code>  xen-delete-image [options] [--hostname=]imageName1 [--hostname=]imageName2
  Filename Options:
   --extension  Specify the file extension to use. An empty extension is equal
                to any extension.
  Help Options:
   --help     Show help information.
   --manual   Read the manual for this script.
   --version  Show the version information and exit.
   --verbose  Show diagnostic output.
  General options:
   --dir      Specify the output directory where images were previously saved.
   --evms     Specify the EVMS container to use.
   --lvm      Specify the LVM volume to use.
   --zpool    Specify the ZFS pool to use.
  Specifying hosts:
   --hostname Specify the image name to delete.
  Testing options:
   --test      Don't complain if we're not invoked by root.</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--dir</b> Specify the output directory where images were previously saved.</dt> 
 
<dt><b>--evms</b> Specify the EVMS container where images were previously saved.</dt> 
 
<dt><b>--help</b> Show help information.</dt> 
 
<dt><b>--hostname</b> Specify the hostname to delete.</dt> 
 
<dt><b>--lvm</b> Specify the LVM volume group where images were previously saved.</dt> 
 
<dt><b>--zpool</b> Specify the ZFS pool where images were previously saved.</dt> 
 
<dt><b>--manual</b> Read the manual for this script.</dt> 
 
<dt><b>--test</b> Do not complain, or exit, if the script is not executed by the root user. (Only works in conjunction with --dir.)</dt> 
 
<dt><b>--version</b> Show the version number and exit.</dt> 

</dl> <h2>DESCRIPTION</h2>
<pre>  xen-delete-image is a simple script which allows you to delete
 Xen instances which have previously been created by xen-create-image.
  You must be root to run this script as it removes the Xen configuration
 file from /etc/xen and potentially removes LVM and EVMS volumes.
  (When invoked with the '--test' flag the script will continue running,
 but will fail to remove anything which the user does not have permission
 to delete.)
</pre> <h2>LOOPBACK EXAMPLE</h2>
<pre>  Assuming that you have three images 'foo', 'bar', and 'baz', stored
 beneath /home/xen the first two may be deleted via:
    xen-delete-image --dir=/home/xen foo bar
  You may also delete them by running:
    xen-delete-image --dir=/home/xen --hostname=foo --hostname=bar
  (The matching Xen configuration files beneath /etc/xen will also be
 removed.)
</pre> <h2>LVM EXAMPLE</h2>
<pre>  Assuming that you have the volume group 'skx-vol' containing three
 Xen instances 'foo', 'bar', and 'baz' the first two may be deleted via:
    xen-delete-image --lvm=skx-vol foo bar
  This will remove the volumes 'foo-disk', 'foo-swap', 'bar-disk',
 and 'bar-swap'.
  Note that if the images were created with &quot;--noswap&quot; then the swap
 volumes will not be present, so will not need to be deleted.
  The Xen configuration files will also be removed from beneath /etc/xen.
</pre> <h2>EVMS EXAMPLE</h2>
<pre>  Assuming that you have the container 'mycontainer' containing three
 Xen instances 'foo', 'bar', and 'baz' the first two may be deleted via:
    xen-delete-image --evms=lvm2/mycontainer --hostname=foo --hostname=bar
  This will remove the volumes 'foo-disk', 'foo-swap', 'bar-disk',
 and 'bar-swap'.
  Note that if the images were created with &quot;--noswap&quot; then the swap
 volumes will not be present, so will not need to be deleted.
  The Xen configuration files will also be removed.
</pre> <h2>AUTHORS</h2>
<pre> Steve Kemp, https://steve.fi/
 Axel Beckert, https://axel.beckert.ch/
 Stéphane Jourdois
</pre> <h2>LICENSE</h2>
<p>Copyright (c) 2005-2009 by Steve Kemp, (c) 2010-2013 by The Xen-Tools Development Team. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The LICENSE file contains the full text of the license.</p>
