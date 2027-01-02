---
title: "gnupod_search(1)"
name: "gnupod_search"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnupod_search/"
description: "gnupod_search.pl – manual page for gnupod_search.pl 1.00"
---

<p>gnupod_search.pl – manual page for gnupod_search.pl 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>gnupod_search.pl [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Search and Remove files</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-m</b>, <b>--mount=DIRECTORY</b></dt> 
<dd>iPod mountpoint. Default is $IPOD_MOUNTPOINT</dd> 
<dt><b>-t</b>, <b>--title=STRING</b></dt> 
<dd>search songs by Title</dd> 
<dt><b>-a</b>, <b>--artist=STRING</b></dt> 
<dd>search songs by Artist</dd> 
<dt><b>-l</b>, <b>--album=STRING</b></dt> 
<dd>search songs by Album</dd> 
<dt><b>-i</b>, <b>--id=INT</b></dt> 
<dd>search songs by ID</dd> 
<dt><b>-g</b>, <b>--genre=STRING</b></dt> 
<dd>search songs by Genre</dd> 
<dt><b>-c</b>, <b>--playcount=COUNT</b></dt> 
<dd>search songs by Playcount</dd> 
<dt><b>-s</b>, <b>--rating=STARS</b></dt> 
<dd>search songs by Rating (1 star = 20, 2 stars = 40 ...)</dd> 
<dt><b>-R</b>, <b>--podcastrss=RSS</b></dt> 
<dd>search songs by podcast-rss</dd> 
<dt><b>-U</b>, <b>--podcastguid=GUID</b></dt> 
<dd>search songs by podcast-guid</dd> 
<dt><b>-b</b>, <b>--bitrate=BITRATE</b></dt> 
<dd>search songs by Bitrate</dd> 
<dt><b>-o</b>, <b>--match-once</b></dt> 
<dd>Search does not need to match multiple times (like ($a || $b || $c))</dd> 
<dt><b>--delete</b></dt> 
<dd>Remove (!) matched songs from the iPod</dd> 
<dt><b>--view=ialt</b></dt> 
<dd>Modify output, default is 'ialt' <p>t = title a = artist r = rating p = path</p> <p>l = album g = genre c = playcount i = id</p> </dd> 
<dt><b>--rename=&quot;KEY=VALUE&quot;</b></dt> 
<dd>Rename KEY into VALUE for matched songs. <p>Example: Rename the Artist 'Jon Doe' into 'Jo<b>h</b>n Doe'</p> <p>gnupod_search.pl --artist=&quot;Jon Doe&quot; --rename=&quot;artist=John Doe&quot;</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Adrian Ulrich</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gnupod@nongnu.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © Adrian Ulrich <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnupod</b> is maintained as a Texinfo manual. If the <b>info program</b> and <b>GNUpod</b> are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gnupod</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
