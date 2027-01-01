---
title: "File::HomeDir::MacOS9(3)"
name: "file-homedir-macos9"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-homedir-macos9/"
description: "File::HomeDir::MacOS9 – Find your home and other directories on legacy Macintosh systems"
---

<p>File::HomeDir::MacOS9 – Find your home and other directories on legacy Macintosh systems</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::HomeDir;
  
  # Find directories for the current user
  $home    = File::HomeDir-&gt;my_home;
  $desktop = File::HomeDir-&gt;my_desktop;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides implementations for determining common user directories on legacy Mac hosts. In normal usage this module will always be used via File::HomeDir.</p>
<p>This module is no longer actively maintained, and is included only for extreme back-compatibility.</p>
<p>Only the &quot;my_home&quot; and &quot;my_desktop&quot; methods are supported.</p> <h2>SUPPORT</h2>
<p>See the support section the main File::HomeDir module.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Sean M. Burke &lt;sburke@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>File::HomeDir</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>Copyright 2017 - 2020 Jens Rehsack</p>
<p>Some parts copyright 2000 Sean M. Burke.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
