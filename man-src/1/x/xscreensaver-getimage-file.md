---

title: "xscreensaver-getimage-file(1)"
name: "xscreensaver-getimage-file"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xscreensaver-getimage-file/"
description: "xscreensaver-getimage-file – select a random image file for use by screen savers"
---

<p>xscreensaver-getimage-file – select a random image file for use by screen savers</p> <h2>SYNOPSIS</h2>
<pre><code>xscreensaver-getimage-file [--verbose] [--no-cache] [--flush-caches] directory-or-URL</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xscreensaver-getimage-file</i> program is a helper program for the xscreensaver hacks that manipulate images. It is invoked by <b>xscreensaver-getimage</b>(6x) as needed.</p>
<p>It prints the name of a randomly-selected image file. The directory is searched recursively. Non-image files and images smaller than 500x500 are excluded.</p>
<p>The directory may also be the URL of an RSS/Atom feed. Enclosed images will be downloaded and cached locally.</p>
<p>The contents of the directory are cached, for performance. The cache is re-generated if 3 hours have passed.</p>
 <h2>OPTIONS</h2>
<p><i>xscreensaver-getimage-file</i> accepts the following options:</p>
<dl> 
<dt><b>--verbose</b></dt> 
<dd>Print diagnostics.</dd> 
<dt><b>--no-cache</b></dt> 
<dd>Ignore the cache when searching for images. This may be slow.</dd> 
<dt><b>--flush-cache</b></dt> 
<dd>Discard all caches immediately. They will be re-generated as needed.</dd> 
<dt><i>directory-or-URL</i></dt> 
<dd>If it is a pathname, it will be searched recursively for images. <p>If it is a URL, it should be an RSS or Atom feed, or an HTML page whose metadata links to its feed. All of the feed's images will be downloaded to a local cache. The URL will be re-polled periodically, downloading any new images and removing expired ones.</p> </dd>
</dl> <h2>FILES</h2>
<p>Depending on your operating system, the filename cache will be one of:</p>
<pre>        $HOME/.cache/xscreensaver/xscreensaver-getimage.cache
        $HOME/tmp/.xscreensaver-getimage.cache
        $HOME/.xscreensaver-getimage.cache
        $HOME/Library/Caches/org.jwz.xscreensaver.getimage.cache</pre>
<p>Images from feeds will be downloaded and cached at one of:</p>
<pre>        $HOME/.cache/xscreensaver/<i>SUBDIR</i>/
        $HOME/tmp/.xscreensaver-feeds/<i>SUBDIR</i>/
        $HOME/.xscreensaver-feeds/<i>SUBDIR</i>/
        $HOME/Library/Caches/org.jwz.xscreensaver.feeds/<i>SUBDIR</i>/</pre> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-settings</b>(1), <b>xscreensaver-getimage</b>(6x)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2022 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 14-Apr-2001.</p>
