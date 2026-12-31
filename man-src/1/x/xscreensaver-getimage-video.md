---

title: "xscreensaver-getimage-video(1)"
name: "xscreensaver-getimage-video"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xscreensaver-getimage-video/"
description: "xscreensaver-getimage-video – grab a video still frame for use by screen savers"
---

<p>xscreensaver-getimage-video – grab a video still frame for use by screen savers</p> <h2>SYNOPSIS</h2>
<pre><code>xscreensaver-getimage-video [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xscreensaver-getimage-video</i> program is a helper program for the xscreensaver hacks that manipulate images. Specifically, it is invoked by <b>xscreensaver-getimage</b>(6x) as needed.</p>
<p>It grabs a single frame of video from the system's video input to a file, and prints the name of that file on stdout. It does this by figuring out which frame-grabbing programs are installed on the system, and invoking the first one it finds.</p> <h2>OPTIONS</h2>
<p><i>xscreensaver-getimage-video</i> accepts the following options:</p>
<dl> 
<dt><b>--verbose</b></dt> 
<dd>Print diagnostics.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b>xscreensaver-settings</b>(1), <b>xscreensaver-getimage</b>(6x), <b>xscreensaver-getimage-file</b>(6x), <b>atitv</b>(1), <b>bttvgrab</b>(1), <b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b>gqcam</b>(1), <b>grab</b>(1), <b>motioneye</b>(1), <b><a href="/docs/linux/man/1-mplayer/">mplayer</a></b>(1), <b>qcam</b>(1), <b><a href="/docs/linux/man/1-streamer/">streamer</a></b>(1), <b><a href="/docs/linux/man/1-v4lctl/">v4lctl</a></b>(1), <b>vidcat</b>(1), <b>vidtomem</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2021 by Jamie Zawinski. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Jamie Zawinski &lt;jwz@jwz.org&gt;, 14-Apr-2001.</p>
