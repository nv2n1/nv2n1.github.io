---
title: "auscope(1)"
name: "auscope"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auscope/"
description: "auscope – Network Audio System Protocol Filter"
---

<p>auscope – Network Audio System Protocol Filter</p> <h2>SYNOPSIS</h2>
<pre><code>auscope [ option ] ...</code></pre><h2>DESCRIPTION</h2>
<p><i>auscope</i> is an audio protocol filter that can be used to view the network packets being sent between an audio application and an audio server.</p>
<p><i>auscope</i> is written in <i>Perl</i>, so you must have <i>Perl</i> installed on your machine in order to run <i>auscope</i>. If your <i>Perl</i> executable is not installed as /usr/local/bin/perl, you should modify the first line of the <i>auscope</i> script to reflect the <i>Perl</i> executable's location. Or, you can invoke <i>auscope</i> as</p>
<p><b>perl auscope</b> [ option ] ...</p>
<p>assuming the <i>Perl</i> executable is in your path.</p>
<p>To operate, <i>auscope</i> must know the port on which it should listen for audio clients, the name of the desktop machine on which the audio server is running and the port to use to connect to the audio server. Both the output port (server) and input port (client) are automatically biased by 8000. The output port defaults to 0 and the input port defaults to 1.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>-i</b><i>&lt;input-port&gt;</i></dt> 
<dd>Specify the port that <i>auscope</i> will use to take requests from clients.</dd> 
<dt><b>-o</b><i>&lt;output-port&gt;</i></dt> 
<dd>Determines the port that <i>auscope</i> will use to connect to the audio server.</dd> 
<dt><b>-h</b><i>&lt;audio server name&gt;</i></dt> 
<dd>Determines the desktop machine name that <i>auscope</i> will use to find the audio server.</dd> 
<dt><b>-v</b><i>&lt;print-level&gt;</i></dt> 
<dd>Determines the level of printing which <i>auscope</i> will provide. The print-level can be 0 or 1. The larger numbers provide greater output detail.</dd>
</dl> <h2>EXAMPLES</h2>
<p>In the following example, <i>mcxterm</i> is the name of the desktop machine running the audio server, which is connected to the TCP/IP network host <i>tcphost</i>. <i>auscope</i> uses the desktop machine with the <b>-h</b> command line option, will listen for client requests on port 8001 and connect to the audio server on port 8000.</p>
<p>Ports (file descriptors) on the network host are used to read and write the audio protocol. The audio client <i>auplay</i> will connect to the audio server via the TCP/IP network host <i>tcphost</i> and port <i>8001</i>:</p>
<dl> 
 
<dd>auscope -i1 -o0 -hmcxterm</dd> 
 
<dd>auplay -audio tcp/tcphost:8001 dial.snd</dd>
</dl>
<p>In the following example, the auscope verbosity is increased to 1, and the audio client <i>autool</i> will connect to the audio server via the network host <i>tcphost</i>, while displaying its graphical interface on another server <i>labmcx</i>:</p>
<dl> 
 
<dd>auscope -i1 -o0 -hmcxterm -v1</dd> 
 
<dd>autool -audio tcp/tcphost:8001 -display labmcx:0.0</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1), <a href="/docs/linux/man/1-perl/">perl</a>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>
