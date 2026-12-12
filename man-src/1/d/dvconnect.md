---

title: "dvconnect(1)"
name: "dvconnect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvconnect/"
description: "dvconnect – receive or transmit raw DV using the video1394 device"
---

<p> dvconnect &#8211; receive or transmit raw DV using the video1394 device</p>
<h2>SYNOPSIS</h2>
<p> <code>dvconnect</code> [ <code>options</code> ] <i>raw dv files or &#8216;&#8211; -&#8216; for stdin/stdout</i></p>
<h2>DESCRIPTION</h2>
<p> <code>dvconnect</code> captures raw DV streams from or sends raw DV streams to the Linux IEEE 1394 video1394 device.</p>
<dl>
<dt><code>--version</code></dt>
<dd> show dvconnect version number.</dd>
<dt><code>-s</code>, <code>--send</code></dt>
<dd> send data instead of capturing.</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> show status information while receiving / sending.</dd>
<dt><code>-c</code>, <code>--channel</code>=<i>number</i></dt>
<dd> channel to send / receive on (range: 0 &#8211; 63, default = 63).</dd>
<dt><code>-k</code>, <code>--kbuffers</code>=<i>number</i></dt>
<dd> number of kernel video1394 frame buffers to use. default = 8.</dd>
<dt><code>--start-frame</code>=<i>count</i></dt>
<dd> start at <i>count</i> frame (defaults to 0).</dd>
<dt><code>-e</code>, <code>--end-frame</code>=<i>count</i></dt>
<dd> end at <i>count</i> frame (defaults to unlimited).</dd>
<dt><code>--cip-n-ntsc</code>=<i>number</i></dt>
<dd> cip n ntsc timing counter (default: 2436).</dd>
<dt><code>--cip-d-ntsc</code>=<i>number</i></dt>
<dd> cip d ntsc timing counter (default: 38400).</dd>
<dt><code>--syt-offset</code>=<i>number</i></dt>
<dd> syt offset (default: 10000 range: 10000-26000).</dd>
<dt><code>-b</code>, <code>--buffers</code>=<i>number</i></dt>
<dd> max number of file io thread buffers to use. default = 250.</dd>
<dt><code>-u</code>, <code>--underrun-data</code>=<i>filename</i></dt>
<dd> file with the frame to send in case of underruns.</dd>
<dt><code>-d</code>, <code>--device</code>=<i>filename</i></dt>
<dd> Specify the video1394 device (default /dev/video1394/0).</dd></dl>
<p> Help Options</p>
<dl>
<dt>&#8211;<code>?</code>, <code>--help</code></dt>
<dd> Show help message.</dd>
<dt><code>--usage</code></dt>
<dd> Display brief usage message.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-playdv/">playdv</a></code>(1),<code><a href="/docs/linux/man/1-dubdv/">dubdv</a></code>(1),<code><a href="/docs/linux/man/1-encodedv/">encodedv</a></code>(1).</p>
<h2>AVAILABILITY</h2>
<p> See <a rel="nofollow" href="http://libdv.sourceforge.net/">http://libdv.sourceforge.net/</a> for the latest version.</p>
<h2>AUTHORS</h2>
<p> <code>dvconnect</code> was written by Peter Schlaile &lt;udbz [at] rz.uni-karlsruhe.de&gt;. </p>
<p> This manual page is based on dvconnect&#8217;s help message and was written by Dan Dennedy &lt;dan [at] dennedy.org&gt;. </p>
