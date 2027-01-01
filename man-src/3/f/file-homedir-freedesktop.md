---
title: "File::HomeDir::FreeDesktop(3)"
name: "file-homedir-freedesktop"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-homedir-freedesktop/"
description: "File::HomeDir::FreeDesktop – Find your home and other directories on FreeDesktop.org Unix"
---

<p>File::HomeDir::FreeDesktop – Find your home and other directories on FreeDesktop.org Unix</p> <h2>DESCRIPTION</h2>
<p>This module provides implementations for determining common user directories. In normal usage this module will always be used via File::HomeDir.</p>
<p>This module can operate only when the command &quot;xdg-user-dir&quot; is available and executable, which is typically achieved by installed a package named &quot;xdg-user-dirs&quot; or similar.</p>
<p>One can find the latest spec at &lt;https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::HomeDir;
  
  # Find directories for the current user
  $home     = File::HomeDir-&gt;my_home;        # /home/mylogin
  $desktop  = File::HomeDir-&gt;my_desktop;
  $docs     = File::HomeDir-&gt;my_documents;
  $music    = File::HomeDir-&gt;my_music;
  $pics     = File::HomeDir-&gt;my_pictures;
  $videos   = File::HomeDir-&gt;my_videos;
  $data     = File::HomeDir-&gt;my_data;
  $config   = File::HomeDir-&gt;my_config;
  
  # Some undocumented ones, expect they don't work - use with caution
  $download    = File::HomeDir-&gt;my_download;
  $publicshare = File::HomeDir-&gt;my_publicshare;
  $templates   = File::HomeDir-&gt;my_templates;
  $cache       = File::HomeDir-&gt;my_cache;</code></pre><h2>AUTHORS</h2>
<p>Jerome Quelin &lt;jquellin@cpan.org&lt;gt&gt;</p>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>File::HomeDir, File::HomeDir::Win32 (legacy)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2011 Jerome Quelin.</p>
<p>Some parts copyright 2010 Adam Kennedy.</p>
<p>Some parts copyright 2017 - 2020 Jens Rehsack</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
