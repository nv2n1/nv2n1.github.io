---
title: "File::HomeDir::Darwin::Cocoa(3)"
name: "file-homedir-darwin-cocoa"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-homedir-darwin-cocoa/"
description: "File::HomeDir::Darwin::Cocoa – Find your home and other directories on Darwin (OS X)"
---

<p>File::HomeDir::Darwin::Cocoa – Find your home and other directories on Darwin (OS X)</p> <h2>DESCRIPTION</h2>
<p>This module provides Darwin-specific implementations for determining common user directories using Cocoa API through Mac::SystemDirectory. In normal usage this module will always be used via File::HomeDir.</p>
<p>Theoretically, this should return the same paths as both of the other Darwin drivers.</p>
<p>Because this module requires Mac::SystemDirectory, if the module is not installed, File::HomeDir will fall back to File::HomeDir::Darwin.</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::HomeDir;
  
  # Find directories for the current user
  $home    = File::HomeDir-&gt;my_home;      # /Users/mylogin
  $desktop = File::HomeDir-&gt;my_desktop;   # /Users/mylogin/Desktop
  $docs    = File::HomeDir-&gt;my_documents; # /Users/mylogin/Documents
  $music   = File::HomeDir-&gt;my_music;     # /Users/mylogin/Music
  $pics    = File::HomeDir-&gt;my_pictures;  # /Users/mylogin/Pictures
  $videos  = File::HomeDir-&gt;my_videos;    # /Users/mylogin/Movies
  $data    = File::HomeDir-&gt;my_data;      # /Users/mylogin/Library/Application Support</code></pre><h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2011 Adam Kennedy.</p>
<p>Copyright 2017 - 2020 Jens Rehsack</p>
