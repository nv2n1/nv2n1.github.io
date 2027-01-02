---
title: "Video::Info::Magic(3)"
name: "video-info-magic"
section: "3"
letter: "v"
url: "/docs/linux/man/3-video-info-magic/"
description: "Video::Info::Magic – Resolve video filetype if possible."
---

<p>Video::Info::Magic – Resolve video filetype if possible.</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  use Video::Info::Magic qw(:all);
  my $type = divine('/path/to/video.mpg' );
  print $type; #MPEG system stream data (maybe)
  ## ... see methods below</code></pre><h3>EXPORT</h3><p>various constants related to video file formats. All are prefixed with "VIDEO_".</p><p>divine(): Employs /usr/share/magic entries to determine a file's type, as well as GUID and other info from Microsoft, mplayer, transcode...</p><h2>AUTHOR</h2>
<pre> Copyright (c) 2002
 Aladdin Free Public License (see LICENSE for details)
 Allen Day &lt;allenday@ucla.edu&gt;
</pre> <h2>SEE ALSO</h2>
<p>Video::Info. magic.</p>
