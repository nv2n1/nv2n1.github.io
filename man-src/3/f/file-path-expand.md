---
title: "File::Path::Expand(3)"
name: "file-path-expand"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-path-expand/"
description: "File::Path::Expand – expand filenames"
---

<p>File::Path::Expand – expand filenames</p> <h2>SYNOPSIS</h2>
<pre><code> use File::Path::Expand;
 print expand_filename("~richardc/foo"); # prints "/home/richardc/foo"</code></pre><h2>DESCRIPTION</h2>
<p>File::Path::Expand expands user directories in filenames. For the simple case it's no more complex than s{^~/}{$HOME/}, but for other cases it consults &quot;getpwent&quot; and does the right thing.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, Richard Clamp. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
