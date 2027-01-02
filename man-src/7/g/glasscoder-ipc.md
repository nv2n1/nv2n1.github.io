---
title: "glasscoder-ipc(7)"
name: "glasscoder-ipc"
section: "7"
letter: "g"
url: "/docs/linux/man/7-glasscoder-ipc/"
description: "glasscoder-ipc – IPC methods for the GlassCoder stream encoder"
---

<p>glasscoder-ipc – IPC methods for the GlassCoder stream encoder</p>

 <h2>SYNOPSIS</h2>
<pre><code>glasscoder [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>glasscoder</b>(1) is an audio encoder that is capable of generating live streams using a variety of formats and sending them to an Icecast or Shoutcast audio streaming server or posting them as HTTP Live Streams [HLS]. For more information regarding its overall capabilities, see the <b>glasscoder</b>(1) man page.</p>

<p>A running <b>glasscoder</b>(1) instance can be monitored and controlled by means of two different IPC methods: its standard input/output streams and HTTP calls.</p>

 <h2>MONITORING VIA STANDARD OUTPUT</h2>
<p><b>glasscoder</b>(1) can output realtime information about current operating state via its standard output and/or error streams. The location and format in which this information is generated is controlled by means of the <b>--errors-to</b> and <b>--meter-data</b> options.</p>

<p>When <b>--errors-to=STDOUT</b> is specified, <b>glasscoder</b>(1) will output error messages on standard output in the following machine-readable format:</p>

 <pre>ER  [<i>priority</i>]  [<i>msg</i>]
</pre> 

<p>where [<i>priority</i>] is an integer the indicates the priority level of the error as defined by the <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) interface and [<i>msg</i>] is a text string describing the error. Each message is terminated by a newline character.</p>

<p>When <b>--meter-data</b> is specified, <b>glasscoder</b>(1) will output realtime audio level information suitable for being rendered as an audio meter display in the following format:</p>

 <pre>ME  [<i>left-lvl</i><i>right-lvl</i>]
</pre> 

<p>where each argument is the current audio level of the corresponding channel in hexidecimal, referenced to 0 dBFS. Each message is terminated by a newline character.</p>

 <h2>CONTROL VIA STANDARD INPUT</h2>
<p><b>glasscoder</b>(1) supports the following command, sent via standard input:</p>

 <pre>MD  [<i>text</i>]
</pre> 

<p>Send the metadata [<i>text</i>] to the stream. The command should be terminated by newline.</p>

 <h2>CONTROL VIA HTTP</h2>
<p>If the <b>--metadata-port=</b><b></b><i>port</i> option is given a non-zero value, metadata updates can be sent to the stream by means of HTTP calls. For details, see the METADATA section of the <b>glasscoder</b>(1) man page.</p>

 <h2>PROXY CONNECTIONS</h2>
<p>It is possible to implement proxy connectors for <b>glasscoder</b>(1)'s IceStreamer server through use of the <b>--server-pipe</b> command switch. This switch will create a UNIX socket which can be used to pipe in open descriptors for player connections by means of ancilliary socket messages with the <b>SCM_RIGHTS</b> message type. See the <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7) man page for more information. A fully worked-out example is also available in the GlassCoder source package in the 'src/tests/' subdirectory.</p>

 <h2>AUTHOR</h2>
<p>Fred Gleason &lt;fredg@paravelsystems.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b>glasscoder</b>(1), <b><a href="/docs/linux/man/3-cmsg/">cmsg</a></b>(3), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>

 <h2>AUTHOR</h2>
<p><b>Fred Gleason</b> &lt;fredg@paravelsystems.com&gt;</p>
<p>Application Author</p>
