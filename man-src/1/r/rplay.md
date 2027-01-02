---
title: "rplay(1)"
name: "rplay"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rplay/"
description: "rplay – play, pause, continue, and stop sounds"
---

<p>rplay – play, pause, continue, and stop sounds</p> <h2>SYNOPSIS</h2>
<pre><code>rplay [options] [sound ...]</code></pre><h2>DESCRIPTION</h2>
<p>rplay is client that communicates with rplayd to play, pause, continue, and stop sounds using both the RPLAY and RPTP protocols. Sound files can be played by rplayd directly if available on the local system or sounds can be sent over the network using UDP or TCP/IP. rplay will attempt to determine whether or not the server has the sound before using the network.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-b BYTES, --buffer-size=BYTES</i></dt> 
<dd>Use of a buffer size of BYTES when playing sounds using RPTP flows. The default is 8K.</dd> 
<dt><i>-c, --continue</i></dt> 
<dd>Continue sounds.</dd> 
<dt><i>-n N, --count=N</i></dt> 
<dd>Number of times to play the sound, default = 1.</dd> 
<dt><i>-N N, --list-count=N</i></dt> 
<dd>Number of times to play all the sounds, default = 1.</dd> 
<dt><i>--list-name=NAME</i></dt> 
<dd>Name this list NAME. rplayd appends sounds with the same NAME into the same sound list -- it plays them sequentially.</dd> 
<dt><i>--help</i></dt> 
<dd>Display helpful information.</dd> 
<dt><i>-h HOST, --host=HOST, --hosts=HOST</i></dt> 
<dd>Specify the rplay host, default = localhost.</dd> 
<dt><i>-i INFO, --info=INFO</i></dt> 
<dd>Audio information for a sound file. This option is intended to be used when sounds are read from standard input. INFO must be of the form: <br/> `format,sample-rate,bits,channels,byte-order,offset' Examples: ulaw,8000,8,1,big-endian,0 <br/> gsm,8000 Shorthand info is provided for Sun's audio devices using the following options: --info-amd, --info-dbri, --info-cs4231. There's also: --info-ulaw and --info-gsm.</dd> 
<dt><i>-p, --pause</i></dt> 
<dd>Pause sounds.</dd> 
<dt><i>--port=PORT</i></dt> 
<dd>Use PORT instead of the default RPLAY/UDP or RPTP/TCP port.</dd> 
<dt><i>-P N, --priority=N</i></dt> 
<dd>Play sounds at priority N (0 &lt;= N &lt;= 255), default = 0.</dd> 
<dt><i>-r, --random</i></dt> 
<dd>Randomly choose one of the given sounds.</dd> 
<dt><i>--reset</i></dt> 
<dd>Tell the server to reset itself.</dd> 
<dt><i>--rplay, --RPLAY</i></dt> 
<dd>Force the use of the RPLAY protocol. The default protocol to be used is determined by checking whether or not the server has local access to the specified sounds. RPLAY is used when sounds are accessible, otherwise RPTP and possibly flows are used. RPLAY will also be used when sound accessibility cannot be determined.</dd> 
<dt><i>--rptp, --RPTP</i></dt> 
<dd>Force the use of the RPTP protocol. See `--rplay' for more information about protocols.</dd> 
<dt><i>-R N, --sample-rate=N</i></dt> 
<dd>Play sounds at sample rate N, default = 0.</dd> 
<dt><i>-s, --stop</i></dt> 
<dd>Stop sounds.</dd> 
<dt><i>--version</i></dt> 
<dd>Print the rplay version and exit.</dd> 
<dt><i>-v N, --volume=N</i></dt> 
<dd>Play sounds at volume N (0 &lt;= N &lt;= 255), default = 127.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>rplayd</i>(8), <i>rptp</i>(1)</p>
