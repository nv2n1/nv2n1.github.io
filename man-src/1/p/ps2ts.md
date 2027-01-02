---
title: "ps2ts(1)"
name: "ps2ts"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ps2ts/"
description: "ps2ts – Extract a program stream from a Transport Stream"
---

<p><code>ps2ts</code> – Extract a program stream from a Transport Stream</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ps2ts</code></td> <td><code>-pid</code> <var>pid</var> | <code>-video</code> | <code>-audio</code> [<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-max</code> <var>max_pkts</var> | <code>-m</code> <var>max_pkts</var>] [<code>-dvd</code> | <code>-notdvd</code> | <code>-nodvd</code>] [<code>-vstream</code> <var>vstream_no</var>] [<code>-astream</code> <var>astream_no</var>] [<code>-ac3stream</code> <var>ac3stream_no</var>] [<code>-host</code> <var>host</var>[:port]] [<code>-vpid</code> <var>vpid_no</var>] [<code>-apid</code> <var>apid_no</var>] [<code>-noaudio</code>] [<code>-pmt</code> <var>pmt_pid_no</var>] [<code>-prepeat</code> <var>pat_freq</var>] [<code>-pad</code> <var>pad_pkts</var>] [<code>-h264</code> | <code>-avc</code> | <code>-h262</code> | <code>-mp42</code> | <code>-vtype</code> <var>video_type</var>] [<code>-dolby</code> <code>dvd</code> | <code>atsc</code>] <var>in_file</var> | <code>-stdin</code> <var>out_file</var> | <code>-stdout</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Convert an H.222 program stream to H.222 transport stream.</p>
<p>This program does not make use of any Program Stream Map packets in the data (mainly because I have yet to see data with any). This means that the program has to determine the stream type of the data based on the first few ES units.</p>
<p>This program does not output more than one video and one audio stream. If the program stream data contains more than one of each, the first will be used, and the others ignored (with a message indicating this).</p>
<p>It is assumed that the video stream will contain DTS values in its PES packets at reasonable intervals, which can be used as PCR values in the transport stream, and thus the video stream's PID can be used as the PCR PID in the transport stream.</p> <h3>Files</h3>
<dl> 
<dt><var>in_file</var></dt> 
<dd>is a file containing the program stream data (but see -stdin below)</dd> 
<dt><var>out_file</var></dt> 
<dd>is a transport stream file (but see -stdout and -host below)</dd>
</dl> <h3>input switches</h3>
<dl> 
<dt><code>-stdin</code></dt> 
<dd>take input from &lt;stdin&gt;, instead of a named file</dd> 
<dt><code>-dvd</code></dt> 
<dd>The PS data is from a DVD. This is the default. This switch has no effect on MPEG-1 PS data.</dd> 
<dt><code>-notdvd</code>, <code>-nodvd</code></dt> 
<dd>The PS data is not from a DVD. The DVD specification stores AC-3 (Dolby), DTS and other audio in a specialised manner in private_stream_1.</dd> 
<dt><code>-vstream</code> <var>vstream_no</var></dt> 
<dd>Take video from video stream <var>vstream_no</var> (0..7). The default is the first video stream found.</dd> 
<dt><code>-astream</code> <var>astream_no</var></dt> 
<dd>Take audio from audio stream <var>astream_no</var> (0..31). The default is the first audio stream found (this includes private_stream_1 on non-DVD streams).</dd> 
<dt><code>-ac3stream</code> <var>astream_no</var></dt> 
<dd>Take audio from AC3 substream <var>ac3stream_no</var> (0..7), from private_stream_1. This implies -dvd. (If audio is being taken from a substream, the user is assumed to have determined which one is wanted, e.g., using psreport)</dd>
</dl> <h3>Output Switches</h3>
<dl> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-host</code> <var>host</var>[:Arport]</dt> 
<dd>Writes output (over TCP/IP) to the named &lt;host&gt;, instead of to a named file. If <var>&lt;port&gt;</var> is not specified, it defaults to 88.</dd> 
<dt><code>-vpid</code> <var>vpid_no</var></dt> 
<dd><var>vpid_no is the video PID to use for the data.</var> Use '-vpid 0x&lt;pid&gt;' to specify a hex value. Defaults to 0x68.</dd> 
<dt><code>-apid</code> <var>apid_no</var></dt> 
<dd><var>apid_no</var> is the audio PID to use for the data. Use '-apid 0x&lt;pid&gt;' to specify a hex value. Defaults to 0x67.</dd> 
<dt><code>-noaudio</code></dt> 
<dd>Don't output the audio data</dd> 
<dt><code>-pmt</code> <var>pmt_pid_no</var></dt> 
<dd><var>pmt_pid_no is the PMT PID to use.</var> Use '-pmt 0x&lt;pid&gt;' to specify a hex value. Defaults to 0x66</dd> 
<dt><code>-prepeat</code> <var>pat_freq</var></dt> 
<dd>Output the program data (PAT/PMT) after every <var>pat_freq</var> PS packs. Defaults to 100.</dd> 
<dt><code>-pad</code> <var>pad_pkts</var></dt> 
<dd>Pad the start with <var>pad_pkts</var> filler TS packets, to allow a TS reader to synchronize with the datastream. Defaults to 8.</dd>
</dl> <h3>General switches</h3>
<dl> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Print a 'v' for each video packet and an 'a' for each audio packet, as it is read</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Only output error messages</dd> 
<dt><code>-max</code> <var>max_pkts</var>, <code>-m</code> <var>max_pkts</var></dt> 
<dd>Maximum number of PS packets to read.</dd>
</dl> <h3>Stream type</h3>
<p>When the TS data is being output, it is flagged to indicate whether it conforms to H.262, H.264, etc. It is important to get this right, as it will affect interpretation of the TS data.</p>
<p>If input is from a file, then the program will look at the start of the file to determine if the stream is H.264 or H.262 data. This process may occasionally come to the wrong conclusion, in which case the user can override the choice using the following switches.</p>
<p>If input is from standard input (via -stdin), then it is not possible for the program to make its own decision on the input stream type. Instead, it defaults to H.262, and relies on the user indicating if this is wrong.</p>
<dl> 
<dt><code>-h264</code>, <code>-avc</code></dt> 
<dd>Force the program to treat the input as MPEG-4/AVC.</dd> 
<dt><code>-h262</code></dt> 
<dd>Force the program to treat the input as MPEG-2.</dd> 
<dt><code>-mp42</code></dt> 
<dd>Force the program to treat the input as MPEG-4/Part 2.</dd> 
<dt><code>-vtype</code> <var>video_type</var></dt> 
<dd>Force the program to treat the input as video of stream type &lt;type&gt; (e.g., 0x42 means AVS video). It is up to the user to specify a valid &lt;type&gt;.</dd>
</dl><p>If the audio stream being output is Dolby (AC-3), then the stream type used to output it differs for DVB (European) and ATSC (USA) data. It may be specified as follows:</p><dl> 
<dt><code>-dolby</code> <code>dvb</code></dt> 
<dd>Use stream type 0x06 (the default)</dd> 
<dt><code>-dolby</code> <code>atsc</code></dt> 
<dd>Use stream type 0x81</dd>
</dl> <h2>SEE ALSO</h2>
<p>esdots(1),</p>
