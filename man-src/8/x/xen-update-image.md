---
title: "xen-update-image(8)"
name: "xen-update-image"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xen-update-image/"
description: "xen-update-image – Update the software installed upon offline Xen images."
---

<p>xen-update-image – Update the software installed upon offline Xen images.</p> <h2>SYNOPSIS</h2>
<pre><code>  xen-update-image [options] imageName1 imageName2 .. imageNameN
  Help Options:
   --help      Show this scripts help information.
   --manual    Read this scripts manual.
   --version   Show the version number and exit.
  General Options:
   --dir       Specify the directory which contains the image(s).
   --lvm       Specify the LVM volume group which contains the image(s).
   --evms      Specify the EVMS container which contains the image(s).</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--dir</b> Specify the directory which contains the image(s).</dt> 
 
<dt><b>--evms</b> Specify the EVMS container which contains the image(s).</dt> 
 
<dt><b>--help</b> Show the script help.</dt> 
 
<dt><b>--lvm</b> Specify the LVM volume group which contains the image(s).</dt> 
 
<dt><b>--manual</b> Read the manual.</dt> 
 
<dt><b>--version</b> Show the version number and exit.</dt> 

</dl> <h2>DESCRIPTION</h2>
<pre>  xen-update-image is a simple script which allows you to update
 a Xen image of Debian which has been created with xen-create-image.
  It does this by mounting the image inside a temporary directory
 then running:
      apt-get update
      apt-get upgrade
  NOTE If the image is already running within Xen this will cause
 corruption otherwise it will allow you to update your image without
 booting it.
</pre> <h2>EXAMPLES</h2>
<pre>  The following assumes there are two images which are not currently
 running.  The images are called 'test.my.flat', and 'x11.my.flat'.
  Updating both images can be accomplished by executing:
     xen-update-images --dir=/home/xen test.my.flat x11.my.flat
</pre> <h2>AUTHORS</h2>
<pre> Steve Kemp, https://steve.fi/
 Axel Beckert, https://axel.beckert.ch/
 Stéphane Jourdois
</pre> <h2>LICENSE</h2>
<p>Copyright (c) 2005-2009 by Steve Kemp, (c) 2010 by The Xen-Tools Development Team. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The LICENSE file contains the full text of the license.</p>
