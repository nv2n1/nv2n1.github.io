---
title: "File::UserDirs(3)"
name: "file-userdirs"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-userdirs/"
description: "File::UserDirs – Find extra media and documents directories"
---

<p>File::UserDirs – Find extra media and documents directories</p> <h2>VERSION</h2>
<p>version 0.09</p> <h2>SYNOPSIS</h2>
<pre><code> use File::UserDirs qw(:all);
 print xdg_desktop_dir; # e.g. /home/user/Desktop</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to find directories as informally specified by the Freedesktop.org xdg-user-dirs software. This gives a mechanism to locate extra directories for media and documents files.</p> <h2>FUNCTIONS</h2>
<p>May be exported on request. Also the group &quot;:all&quot; is defined which exports all methods.</p> <h3>xdg_desktop_dir</h3>
<pre> my $dir = xdg_desktop_dir;
</pre>
<p>Returns the desktop directory. Unless changed by the user, this is the directory <i>Desktop</i> in the home directory.</p> <h3>xdg_documents_dir</h3>
<pre> my $dir = xdg_documents_dir;
</pre>
<p>Returns the documents directory. Unless changed by the user, this is the home directory.</p> <h3>xdg_download_dir</h3>
<pre> my $dir = xdg_download_dir;
</pre>
<p>Returns the download directory. Unless changed by the user, this is the home directory.</p> <h3>xdg_music_dir</h3>
<pre> my $dir = xdg_music_dir;
</pre>
<p>Returns the music directory. Unless changed by the user, this is the home directory.</p> <h3>xdg_pictures_dir</h3>
<pre> my $dir = xdg_pictures_dir;
</pre>
<p>Returns the pictures directory. Unless changed by the user, this is the home directory.</p> <h3>xdg_publicshare_dir</h3>
<pre> my $dir = xdg_publicshare_dir;
</pre>
<p>Returns the public share directory. Unless changed by the user, this is the home directory.</p> <h3>xdg_templates_dir</h3>
<pre> my $dir = xdg_templates_dir;
</pre>
<p>Returns the templates directory. Unless changed by the user, this is the home directory.</p> <h3>xdg_videos_dir</h3>
<pre> my $dir = xdg_videos_dir;
</pre>
<p>Returns the videos directory. Unless changed by the user, this is the home directory.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;&quot;xdg-user-dir&quot; failed to start: %s&quot;</dt> 
<dd>The executable &quot;xdg-user-dir&quot; could not be run, most likely because it was not installed. See &quot;DEPENDENCIES&quot;.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>The location of the directories can be specified by the user in the file <i></i><i>$XDG_CONFIG_HOME</i><i>/user-dirs.dirs</i>. It is a shell file setting a number of environment variables. To find the exact pathname from Perl, run:</p>

<pre> use File::BaseDir qw(config_home);
 print config_home('user-dirs.dirs');
</pre> <h3>Example customised <i>user-dirs.dirs</i></h3>
<pre> XDG_DESKTOP_DIR=&quot;$HOME/Workspace&quot;
 XDG_DOCUMENTS_DIR=&quot;$HOME/Files&quot;
 XDG_DOWNLOAD_DIR=&quot;$HOME/Files/Downloads&quot;
 XDG_MUSIC_DIR=&quot;$HOME/Files/Audio&quot;
 XDG_PICTURES_DIR=&quot;$HOME/Files/Images&quot;
 XDG_PUBLICSHARE_DIR=&quot;$HOME/public_html&quot;
 XDG_TEMPLATES_DIR=&quot;$HOME/Files/Document templates&quot;
 XDG_VIDEOS_DIR=&quot;$HOME/Files/Video&quot;
</pre> <h2>DEPENDENCIES</h2>
<p>This module requires the executable <i>xdg-user-dir</i> from the package &quot;xdg-user-dirs&quot;. Source code is available from &lt;http://cgit.freedesktop.org/xdg/xdg-user-dirs/&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003-2021 by Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
