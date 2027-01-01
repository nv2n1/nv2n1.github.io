---
title: "mkThumbs(1)"
name: "mkthumbs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkthumbs/"
description: "mkThumbs – script to create thumbnails from an ogg video file"
---

<p>mkThumbs – script to create thumbnails from an ogg video file</p> <h2>SYNOPSIS</h2>
<pre><code>mkThumbs file.ogv &lt;number of thumbs&gt; &lt;additional options&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>mkThumbs</b> creates a series of thumbnails over a video file with regards to the video length.</p>
 <h2>EXAMPLE</h2>
<p><i>mkThumb myvideo.ogv 10</i></p>
<p>creates 10 thumbnails across the video file.</p>
<p><i>mkThumb myvideo.ogv 10 -s0x200 -opng</i></p>
<p>creates 10 thumbnails across the video file with a height of 200 pixel and in PNG format.</p>
 <h2>AUTHOR</h2>
<p>Joern Seger &lt;yorn at gmx dot net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggcut/">oggCut</a></b>(1), <b><a href="/docs/linux/man/1-oggjoin/">oggJoin</a></b>(1), <b><a href="/docs/linux/man/1-oggsplit/">oggSplit</a></b>(1), <b><a href="/docs/linux/man/1-oggresize/">oggResize</a></b>(1), <b><a href="/docs/linux/man/1-oggslideshow/">oggSlideshow</a></b>(1), <b><a href="/docs/linux/man/1-oggthumb/">oggThumb</a></b>(1), <b><a href="/docs/linux/man/1-oggsilence/">oggSilence</a></b>(1)</p>
