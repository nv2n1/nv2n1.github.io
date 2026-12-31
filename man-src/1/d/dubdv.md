---

title: "dubdv(1)"
name: "dubdv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dubdv/"
description: "dubdv – insert audio into a digital video stream"
---

<p>dubdv – insert audio into a digital video stream</p> <h2>SYNOPSIS</h2>
<pre><code>dubdv [ options ] audio_inputfR [ filename or - for stdin ]</code></pre><h2>DESCRIPTION</h2>
<p><b>dubdv</b> reads the audio from a WAV file or the OSS DSP device and overwrites the existing audio in a raw DV file or stream.</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>show dubdv version number.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show encoder statistics / status information.</dd> 
<dt><b>-a</b>, <b>--audio-input</b>=<i>filter-name</i></dt> 
<dd>Choose audio-input-filter: [none, &gt;wav&lt;, dsp] WAV is the default <i>audio_input</i> format.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>filter-name</i></dt> 
<dd>Choose output-filter: [&gt;raw&lt;]</dd> 
<dt><b>-t</b>, <b>--truncate</b></dt> 
<dd>truncate output at end of DV input.</dd> 
<dt><b>-r</b>, <b>--repeat</b>=<i>count</i></dt> 
<dd>repeat the first video frame <i>count</i> times. This option does not dub audio into the repeated frame.</dd>
</dl>
<p>Help Options</p>
<dl> 
<dt>-<b>?</b>, <b>--help</b></dt> 
<dd>Show help message.</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-playdv/">playdv</a></b>(1),<b><a href="/docs/linux/man/1-dvconnect/">dvconnect</a></b>(1),<b><a href="/docs/linux/man/1-encodedv/">encodedv</a></b>(1).</p> <h2>AVAILABILITY</h2>
<p>See http://libdv.sourceforge.net/ for the latest version.</p> <h2>AUTHORS</h2>
<p><b>dubdv</b> was written by James Bowman &lt;jamesb@excamera.com&gt; and Peter Schlaile &lt;udbz@rz.uni-karlsruhe.de&gt;.</p>
<p>This manual page is based on dubdv's help message and was written by Dan Dennedy &lt;dan@dennedy.org&gt;.</p>
