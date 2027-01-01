---
title: "File::HomeDir::Windows(3)"
name: "file-homedir-windows"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-homedir-windows/"
description: "File::HomeDir::Windows – Find your home and other directories on Windows"
---

<p>File::HomeDir::Windows – Find your home and other directories on Windows</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::HomeDir;
  
  # Find directories for the current user (eg. using Windows XP Professional)
  $home    = File::HomeDir-&gt;my_home;        # C:\Documents and Settings\mylogin
  $desktop = File::HomeDir-&gt;my_desktop;     # C:\Documents and Settings\mylogin\Desktop
  $docs    = File::HomeDir-&gt;my_documents;   # C:\Documents and Settings\mylogin\My Documents
  $music   = File::HomeDir-&gt;my_music;       # C:\Documents and Settings\mylogin\My Documents\My Music
  $pics    = File::HomeDir-&gt;my_pictures;    # C:\Documents and Settings\mylogin\My Documents\My Pictures
  $videos  = File::HomeDir-&gt;my_videos;      # C:\Documents and Settings\mylogin\My Documents\My Video
  $data    = File::HomeDir-&gt;my_data;        # C:\Documents and Settings\mylogin\Local Settings\Application Data</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Windows-specific implementations for determining common user directories. In normal usage this module will always be used via File::HomeDir.</p>
<p>Internally this module will use Win32::GetFolderPath to fetch the location of your directories. As a result of this, in certain unusual situations (usually found inside large organizations) the methods may return UNC paths such as &quot;\\cifs.local\home$&quot;.</p>
<p>If your application runs on Windows and you want to have it work comprehensively everywhere, you may need to implement your own handling for these paths as they can cause strange behaviour.</p>
<p>For example, stat calls to UNC paths may work but block for several seconds, but <b>opendir()</b> may not be able to read any files (creating the appearance of an existing but empty directory).</p>
<p>To avoid complicating the problem any further, in the rare situation that a UNC path is returned by &quot;GetFolderPath&quot; the usual -d validation checks will <b>not</b> be done.</p> <h2>SUPPORT</h2>
<p>See the support section the main File::HomeDir module.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Sean M. Burke &lt;sburke@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>File::HomeDir, File::HomeDir::Win32 (legacy)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2011 Adam Kennedy.</p>
<p>Copyright 2017 - 2020 Jens Rehsack</p>
<p>Some parts copyright 2000 Sean M. Burke.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
