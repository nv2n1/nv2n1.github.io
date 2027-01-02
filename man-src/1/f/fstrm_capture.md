---
title: "fstrm_capture(1)"
name: "fstrm_capture"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fstrm_capture/"
description: "fstrm_capture – Receive and save Frame Streams data from a socket."
---

<p>fstrm_capture – Receive and save Frame Streams data from a socket.</p>
 <h2>SYNOPSIS</h2>
<p>fstrm_capture -t content-type -w filename [ -u socket-path ] [ -a IP -p port ] [ -c max-connections ] [ -b buffer-size ] [ -s seconds ] [ --gmtime ] [ --localtime ] [ -d [-d ...] ]</p><p>fstrm_capture --type content-type --write filename [ --unix socket-path ] [ --tcp IP --port port ] [ --maxconns max-connections ] [ --buffersize buffer-size ] [ --split seconds ] [ --gmtime ] [ --localtime ] [ --debug [--debug ...] ]</p><h2>DESCRIPTION</h2>
<p><b>fstrm_capture</b> listens on a UNIX domain or TCP socket, receives Frame Streams data, and writes the data to a file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-w <i>filename</i><b> | --write </b><i>filename </i><b></b></b></dt> 
<dd>Write data to the file <i>filename</i>. <p>If the <b>--gmtime</b> or <b>--localtime</b> option is given, <i>filename</i> is preprocessed with <b>strftime()</b>. This will allow specifying a format string which includes the date and time, for example, for the created filename.</p> <p>If <i>filename</i> is &quot;-&quot; and standard output is not connected to a terminal, <b>fstrm_capture</b> will write to standard output. Output splitting (<b>-s</b>) may not be used with a <i>filename</i> of &quot;-&quot;.</p> <p>Sending <i>SIGHUP</i> to <b>fstrm_capture</b> will flush any buffered output to the file. Sending <i>SIGUSR1</i> will close and reopen the file.</p>  </dd> 
<dt><b>-t <i>content-type</i><b> | --type </b><i>content-type</i><b></b></b></dt> 
<dd>Specify the <i>content-type</i> to receive from the socket and write to the output <i>filename</i>.  </dd> 
<dt><b>-u <i>socket-path</i><b> | --unix </b><i>socket-path</i><b></b></b></dt> 
<dd>Listen on the Unix domain socket <i>socket-path</i> to receive Frame Streams data. Only one of <b>-u</b> or <b>-a</b> may be given.  </dd> 
<dt><b>-a <i>IP</i><b> | --tcp </b><i>IP</i><b></b></b></dt> 
<dd>Listen for TCP connections on address <i>IP</i> to receive Frame Streams data. Only one of <b>-u</b> or <b>-a</b> may be given. Use of <b>-a</b> requires a port given with <b>-p</b>.  </dd> 
<dt><b>-p <i>port</i><b> | --port </b><i>port</i><b></b></b></dt> 
<dd>If <b>-a</b> is given, listen on TCP port <i>port</i> to receive Frame Streams data.  </dd> 
<dt><b>-c <i>max-conns</i><b> | --maxconns </b><i>max-conns</i><b></b></b></dt> 
<dd>Allow at most <i>max-conns</i> concurrent connections. If not specified, concurrent connections are not limited.  </dd> 
<dt><b>-b <i>buffersize</i><b> | --buffersize </b><i>buffersize</i><b></b></b></dt> 
<dd>Set read buffer size to <i>buffersize</i> bytes. Combined with <b>-c</b>, this can be used to limit the total memory usage of <b>fstrm_capture</b>. The <i>buffersize</i> also affects the maximum frame size which <b>fstrm_capture</b> will accept. Frames larger than <i>buffersize</i>, including the 4-byte framing overhead, will be discarded. <p>The default <i>buffersize</i> is 262144 (256KiB).</p>  </dd> 
<dt><b>-s <i>interval</i><b> | --split </b><i>interval</i><b></b></b></dt> 
<dd>Reopen output file every <i>interval</i> seconds. Requires the use of either the <b>--gmtime</b> or <b>--localtime</b> options. <p>Note that this file rotation is triggered by incoming data, so it may be delayed after the interval.</p>  </dd> 
<dt><b>--gmtime</b></dt> 
<dd>Process the <b>--write</b> filename through <b>strftime()</b> with the current time in GMT. This <b>--gmtime</b> option may be used to provide a timestamped output file when starting <b>fstrm_capture</b> or when reopening an output file using the <b>--split</b> option or when receiving a <i>SIGUSR1</i> signal.  </dd> 
<dt><b>--localtime</b></dt> 
<dd>Process the <b>--write</b> filename through <b>strftime()</b> with the current time in the system local time zone. This <b>--localtime</b> option may be used to provide a timestamped output file when starting <b>fstrm_capture</b> or when reopening an output file using the <b>--split</b> option or when receiving a <i>SIGUSR1</i> signal.   </dd> 
<dt><b>-d [ -d ... ] | --debug [ --debug ]</b></dt> 
<dd>Increase debugging level. Without <b>-d</b>, <b>fstrm_capture</b> prints only critical error messages. Up to five <b>-d</b> options may be specified, after which more repetitions will have no effect.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Receive dnstap data and save to hourly rotating files (with a converted filename such as <i>/var/log/dnstap/dnstap-2018-05-04-12:58:48.fstrm</i>).</p>

<pre>	fstrm_capture -t protobuf:dnstap.Dnstap \
		-u /var/run/named/dnstap.sock \
		-w /var/log/dnstap/dnstap-%F-%T.fstrm \
		-s 3600 --gmtime</pre>
 <h2>SEE ALSO</h2>
<p><b>fstrm_dump</b>(1), <b>fstrm_replay</b>(1), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <br/> Frame Streams C Library <b>https://farsightsec.github.io/fstrm</b></p>
