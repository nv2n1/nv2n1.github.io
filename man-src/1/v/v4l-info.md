---

title: "v4l-info(1)"
name: "v4l-info"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v4l-info/"
description: "v4l-info – dump video4linux(2) device info to stdout"
---

<p>v4l-info – dump video4linux(2) device info to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>v4l-info [ device ]</code></pre><h2>DESCRIPTION</h2>
<p><b>v4l-info</b> just prints the v4l(2) device info, i.e. calls lots of ioctls and dumps the results to stdout. It optionally accepts the device you want to query. Default is /dev/video0.</p>
<p>Was written to help debug drivers, probably not that useful for end users ...</p> <h2>AUTHOR</h2>
<p>Gerd Knorr &lt;kraxel@bytesex.org&gt;</p>
