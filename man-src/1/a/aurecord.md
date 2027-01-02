---
title: "aurecord(1)"
name: "aurecord"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aurecord/"
description: "aurecord – record a sound file from a Network Audio System server"
---

<p>aurecord – record a sound file from a Network Audio System server</p> <h2>SYNOPSIS</h2>
<pre><code>aurecord [-audio servername] [-file format] [-data format] [-rate sample rate] [-mode input mode] [-gain input gain] [-time seconds] [-comment comment] [-?] filename</code></pre><h2>DESCRIPTION</h2>
<p>The <i>aurecord</i> program can be used to record audio data from a Network Audio System server into a file. The recording will continue until either the specified time has elapsed or <i>aurecord</i> receives a SIGINT or SIGTERM signal.</p> <h2>OPTIONS</h2>
<p>The following options may be used with the <i>aurecord</i> program:</p>
<dl> 
<dt><b>-audio</b> <i>servername</i></dt> 
<dd>The Network Audio System server from which the file should be recorded.</dd> 
<dt><b>-file</b> <i>format</i></dt> 
<dd>The file format to be used for the recorded audio data. The -? option will display a list of valid file formats. The default file format is Sun/NeXT.</dd> 
<dt><b>-data</b> <i>format</i></dt> 
<dd>The data format to be used for the recorded audio data. The -? option will display a list of valid data formats. Note that each file format may only support selected data formats. The default data format is 8-bit uLAW.</dd> 
<dt><b>-rate</b> <i>sample rate</i></dt> 
<dd>The sampling rate (in hertz) for the recording. The default rate is 8000 Hz.</dd> 
<dt><b>-mode</b> <i>input mode</i></dt> 
<dd>Some Network Audio System servers may have different input amplification modes for microphone input versus line level input. This option allows the amplification mode to be specified. The two modes available are &quot;mic&quot; for microphone input and &quot;line&quot; for line level input. The default mode is &quot;mic&quot;.</dd> 
<dt><b>-gain</b> <i>input gain</i></dt> 
<dd>The input gain level in percent. The default is 75%.</dd> 
<dt><b>-time</b> <i>seconds</i></dt> 
<dd>The time, in seconds, for the recording. If this option is not used, <i>aurecord</i> will record until a SIGINT or SIGTERM signal is received.</dd> 
<dt><b>-comment</b> <i>comment</i></dt> 
<dd>A comment to be stored in the data file.</dd> 
<dt><b>-?</b></dt> 
<dd>Displays a usage message and a list of supported file and data formats.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>
