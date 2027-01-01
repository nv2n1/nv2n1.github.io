---
title: "File::HomeDir::Unix(3)"
name: "file-homedir-unix"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-homedir-unix/"
description: "File::HomeDir::Unix – Find your home and other directories on legacy Unix"
---

<p>File::HomeDir::Unix – Find your home and other directories on legacy Unix</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::HomeDir;
  
  # Find directories for the current user
  $home    = File::HomeDir-&gt;my_home;        # /home/mylogin
  $desktop = File::HomeDir-&gt;my_desktop;     # All of these will... 
  $docs    = File::HomeDir-&gt;my_documents;   # ...default to home...
  $music   = File::HomeDir-&gt;my_music;       # ...directory
  $pics    = File::HomeDir-&gt;my_pictures;    #
  $videos  = File::HomeDir-&gt;my_videos;      #
  $data    = File::HomeDir-&gt;my_data;        #</code></pre><h2>DESCRIPTION</h2>
<p>This module provides implementations for determining common user directories. In normal usage this module will always be used via File::HomeDir.</p> <h2>SUPPORT</h2>
<p>See the support section the main File::HomeDir module.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Sean M. Burke &lt;sburke@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>File::HomeDir, File::HomeDir::Win32 (legacy)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>Copyright 2017 - 2020 Jens Rehsack</p>
<p>Some parts copyright 2000 Sean M. Burke.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
