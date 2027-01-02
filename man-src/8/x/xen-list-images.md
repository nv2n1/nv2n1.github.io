---
title: "xen-list-images(8)"
name: "xen-list-images"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xen-list-images/"
description: "xen-list-images – List all the created and configured Xen images."
---

<p>xen-list-images – List all the created and configured Xen images.</p> <h2>SYNOPSIS</h2>
<pre><code>  xen-list-image [options]
  Filename Options:
   --extension  Specify the file extension to use. An empty extension is equal
                to any extension.
  Help Options:
   --help     Show this scripts help information.
   --manual   Read this scripts manual.
   --version  Show the version number and exit.
  Testing options:
   --test     Specify an alternate Xen configuration directory.</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b> Show the scripts help information.</dt> 
 
<dt><b>--manual</b> Read the manual.</dt> 
 
<dt><b>--test</b> This flag causes the script to load the Xen configuration files from a different directory than the default of <b>/etc/xen</b>.</dt> 
 
<dt><b>--version</b> Show the version number and exit.</dt> 

</dl> <h2>DESCRIPTION</h2>
<pre>  xen-list-images is a simple script which will display all the
 Xen images which have been created.
  This works by iterating over all files matching the pattern
 /etc/xen/*.cfg which is what the xen-create-image script would
 create.
  For each instance which has been created we'll display the name,
 and then either the IP address configured, or &quot;DHCP&quot; to denote
 a dynamic host.
</pre> <h2>TODO</h2>
<pre>  It should be possible to determine the disk(s) used by the images,
 and then display their sizes.
</pre> <h2>AUTHORS</h2>
<pre> Steve Kemp, https://steve.fi/
 Stéphane Jourdois
</pre> <h2>LICENSE</h2>
<p>Copyright (c) 2005-2009 by Steve Kemp, (c) 2010-2013 by The Xen-Tools Development Team. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The LICENSE file contains the full text of the license.</p>
