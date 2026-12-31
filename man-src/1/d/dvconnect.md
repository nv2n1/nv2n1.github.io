---

title: "dvconnect(1)"
name: "dvconnect"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvconnect/"
description: "dvconnect – receive or transmit raw DV using the video1394 device"
---

<p>dvconnect – receive or transmit raw DV using the video1394 device</p> <h2>SYNOPSIS</h2>
<pre><code>dvconnect [ options ] raw dv files or '-- -' for stdin/stdout</code></pre><h2>DESCRIPTION</h2>
<p><b>dvconnect</b> captures raw DV streams from or sends raw DV streams to the Linux IEEE 1394 video1394 device.</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>show dvconnect version number.</dd> 
<dt><b>-s</b>, <b>--send</b></dt> 
<dd>send data instead of capturing.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show status information while receiving / sending.</dd> 
<dt><b>-c</b>, <b>--channel</b>=<i>number</i></dt> 
<dd>channel to send / receive on (range: 0 - 63, default = 63).</dd> 
<dt><b>-k</b>, <b>--kbuffers</b>=<i>number</i></dt> 
<dd>number of kernel video1394 frame buffers to use. default = 8.</dd> 
<dt><b>--start-frame</b>=<i>count</i></dt> 
<dd>start at <i>count</i> frame (defaults to 0).</dd> 
<dt><b>-e</b>, <b>--end-frame</b>=<i>count</i></dt> 
<dd>end at <i>count</i> frame (defaults to unlimited).</dd> 
<dt><b>--cip-n-ntsc</b>=<i>number</i></dt> 
<dd>cip n ntsc timing counter (default: 2436).</dd> 
<dt><b>--cip-d-ntsc</b>=<i>number</i></dt> 
<dd>cip d ntsc timing counter (default: 38400).</dd> 
<dt><b>--syt-offset</b>=<i>number</i></dt> 
<dd>syt offset (default: 10000 range: 10000-26000).</dd> 
<dt><b>-b</b>, <b>--buffers</b>=<i>number</i></dt> 
<dd>max number of file io thread buffers to use. default = 250.</dd> 
<dt><b>-u</b>, <b>--underrun-data</b>=<i>filename</i></dt> 
<dd>file with the frame to send in case of underruns.</dd> 
<dt><b>-d</b>, <b>--device</b>=<i>filename</i></dt> 
<dd>Specify the video1394 device (default /dev/video1394/0).</dd>
</dl>
<p>Help Options</p>
<dl> 
<dt>-<b>?</b>, <b>--help</b></dt> 
<dd>Show help message.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-playdv/">playdv</a></b>(1),<b><a href="/docs/linux/man/1-dubdv/">dubdv</a></b>(1),<b><a href="/docs/linux/man/1-encodedv/">encodedv</a></b>(1).</p> <h2>AVAILABILITY</h2>
<p>See http://libdv.sourceforge.net/ for the latest version.</p> <h2>AUTHORS</h2>
<p><b>dvconnect</b> was written by Peter Schlaile &lt;udbz@rz.uni-karlsruhe.de&gt;.</p>
<p>This manual page is based on dvconnect's help message and was written by Dan Dennedy &lt;dan@dennedy.org&gt;.</p>
