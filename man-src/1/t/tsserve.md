---
title: "tsserve(1)"
name: "tsserve"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsserve/"
description: "tsserve – get info about the streams within a transport stream"
---

<p><code>tsserve</code> – get info about the streams within a transport stream</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tsserve</code></td> <td>[<code>-details</code>] [<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-quiet</code> | <code>-q</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-port</code> <var>port_no</var>] [<code>-noaudio</code>] [<code>-pad</code> <var>filler_pkts</var>] [<code>-noseqhdr</code>] [<code>-prepeat</code> <var>pat_freq</var>] [<code>-h264</code> | <code>-avc</code> | <code>-h262</code>] [<code>-dolby</code> <code>dvb</code> | <code>atsc</code>] [<code>-0</code>] <var>file0</var> [<code>-1</code> <var>file1</var>] [<code>-2</code> <var>file2</var>] ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Act as a server which plays the given file (containing Transport Stream or Program Stream data). The output is always Transport Stream.</p> <h3>Input:</h3>
<dl> 
<dt><var>infile</var></dt> 
<dd>An H.222.0 TS or PS file to serve to the client. This will be treated as file 0 (see below).</dd> 
<dt><code>-0</code> <var>file0</var> .. <code>-9</code> <var>file9</var></dt> 
<dd>Specify files 0 through 9, selectable with command characters 0 through 9. The lowest numbered file will be the default for display.</dd>
</dl> <h3>General Switches:</h3>
<dl> 
<dt><code>-details</code></dt> 
<dd>Print out more detailed help information, including some less common options.</dd> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output additional diagnostic messages</dd> 
<dt><code>-q</code>, <code>-quiet</code></dt> 
<dd>Suppress informational and warning messages</dd> 
<dt><code>-port</code> <var>port_no</var></dt> 
<dd>Listen for a client on port <var>port_no</var> [default = 88]</dd> 
<dt><code>-noaudio</code></dt> 
<dd>Ignore any audio data</dd> 
<dt><code>-pad</code> <var>filler_pkts</var></dt> 
<dd>Pad the start of the output with <var>filler_pkts</var> filler TS packets, to allow the client to synchronize with the datastream. [default = 8]</dd> 
<dt><code>-noseqhdr</code></dt> 
<dd>Do not output sequence headers for fast forward/reverse data. Only relevant to H.262 data.</dd>
</dl> <h3>Program Stream Switches:</h3>
<dl> 
<dt><code>-prepeat</code> <var>pat_freq</var></dt> 
<dd>Output the program data (PAT/PMT) after every <var>pat_freq</var> PS packs. [default = 100]</dd> 
<dt><code>-h264</code>, <code>-avc</code></dt> 
<dd>Force the program to treat the input as MPEG-4/AVC.</dd> 
<dt><code>-h262</code></dt> 
<dd>Force the program to treat the input as MPEG-2.</dd>
</dl>
<p>Both of these affect the stream type of the output data.</p>
<p>If the audio stream being output is Dolby (AC-3), then the stream type used to output it differs for DVB (European) and ATSC (USA) data. It may be specified as follows:</p>
<dl> 
<dt><code>-dolby</code> <code>dvb</code></dt> 
<dd>Use stream type 0x06. [default]</dd> 
<dt><code>-dolby</code> <code>atsc</code></dt> 
<dd>Use stream type 0x81</dd>
</dl>
<p>For information on using the program in other modes, see <code>-details.</code></p> <h2>SEE ALSO</h2>
<p>tsinfo(1), pcapreport(1)</p>
