---
title: "fstrm_replay(1)"
name: "fstrm_replay"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fstrm_replay/"
description: "fstrm_replay – Replay saved Frame Streams data to a socket connection."
---

<p>fstrm_replay – Replay saved Frame Streams data to a socket connection.</p>
 <h2>SYNOPSIS</h2>
<p>fstrm_replay -t content-type -r file [ -r file ... ] [ -u socket-path ] [ -a IP -p port ]</p><p>fstrm_replay --type content-type --read file [ --read file ... ] [ --unix socket-path ] [ --tcp IP --port port ]</p><h2>DESCRIPTION</h2>
<p><b>fstrm_replay</b> connects to a Frame Streams receiver on either the given UNIX domain <i>socket-path</i> or TCP <i>address</i> and <i>port</i>, then reads and sends data of the supplied <i>content-type</i> from the given <i>file(s)</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-t <i>content-type</i><b> | --type </b><i>content-type</i><b></b></b></dt> 
<dd>Specify the <i>content-type</i> to read from files and send to the Frame Streams socket. Files whose content-type differ are skipped. If the socket server does not accept the <i>content-type</i>, <b>fstrm_replay</b> will fail.  </dd> 
<dt><b>-r <i>file</i><b> | --read </b><i>file</i><b></b></b></dt> 
<dd>Read data from <i>file</i>. Multiple files can be given with multiple <b>-r</b> options. Files which cannot be opened, or do not contain valid Frame Streams data will be skipped.  </dd> 
<dt><b>-u <i>socket-path</i><b> | --unix </b><i>socket-path</i></b></dt> 
<dd>Connect to Unix domain <i>socket-path</i> to write Frame Streams data. Only one of <b>-u</b> or <b>-a</b> may be given.  </dd> 
<dt><b>-a <i>IP</i><b> | --tcp </b><i>IP</i><b></b></b></dt> 
<dd>Connect to TCP address <i>IP</i> to write Frame Streams data. Only one of <b>-u</b> or <b>-a</b> may be given. Use of <b>-a</b> requires a port given with <b>-p</b>.  </dd> 
<dt><b>-p <i>port</i><b> | --port </b><i>port</i><b></b></b></dt> 
<dd>If <b>-a</b> is given, use TCP port <i>port</i> to write Frame Streams data.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Replay dnstap data over UNIX domain socket:</p>

<pre>	fstrm_replay -t protobuf:dnstap.Dnstap \
		-u /var/run/named/dnstap.sock -r dnstap-log.fstrm</pre>
 <h2>SEE ALSO</h2>
<p><b>fstrm_capture</b>(1), <b>fstrm_dump</b>(1), <br/> Frame Streams C Library <b>https://farsightsec.github.io/fstrm</b></p>
