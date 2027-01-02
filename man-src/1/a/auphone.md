---
title: "auphone(1)"
name: "auphone"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auphone/"
description: "auphone – a simple telephone client"
---

<p>auphone – a simple telephone client</p> <h2>SYNOPSIS</h2>
<pre><code>auphone [-a servername] [-v volume] [-l latency] [-r filename]</code></pre><h2>DESCRIPTION</h2>
<p><i>auphone</i> allows two-way real time voice communication between two audio servers.</p> <h2>OPTIONS</h2>
<p>The following options can be used with <i>auphone</i>:</p>
<dl> 
<dt><b>-a</b> <i>servername</i></dt> 
<dd>This option specifies the audio server to which <i>auphone</i> should connect.</dd> 
<dt><b>-v</b> <i>volume</i></dt> 
<dd>This is the volume, in percent, for the incoming ring sound. The default is 15 percent.</dd> 
<dt><b>-l</b> <i>latency</i></dt> 
<dd>This is the latency, in seconds, of the auphone connection. A lower value will result in better real-time communications at the expense of possibly overloading the server (causing dropouts) and a greater network duty cycle. A higher value will lessen the load on the server and decrease the network duty cycle but will increase the communications delay. The default value is .25 seconds.</dd> 
<dt><b>-r</b> <i>filename</i></dt> 
<dd>You can personalize your incoming ringing sound using the <i>-r</i> option. Simply specify the filename of an audio file to use for the incoming ring sound. Note that this sound will be looped.</dd>
</dl> <h2>USAGE</h2>
<p>To place a call, enter the address of the audio server that you wish to connect with in the <i>Who</i> text field. Then hit RETURN or click on the <b>Call</b> button. If the callee is accepting calls, you should hear a ringing sound. If the callee answers, the username and server address of the callee will be displayed. To disconnect, click on the <b>Hangup</b> button.</p>
<p>To receive incoming calls, you must already be running <i>auphone</i>. To answer an incoming call, click on the <b>Answer</b> button. You may also determine who's calling before you answer by clicking on the <b>Caller ID</b> button.</p>
<p>Once you're connected, the <b>Volume</b> slider controls the volume of the speaker output and the <b>Input Gain</b> slider and <b>Input</b> <b>Mode</b> toggle control the gain and mode of the microphone or line input.</p> <h2>AUPHONE AND THE ATHENA WIDGET SET</h2>
<p><i>auphone</i> uses the X Toolkit Intrinsics and the Athena Widget Set. For more information, see the Athena Widget Set documentation.</p> <h2>ENVIRONMENT</h2>
<p>In addition to the standard toolkit environment variables, the following environment variables are used by <i>auphone</i>:</p>
<dl> 
<dt><b>AUDIOSERVER</b></dt> 
<dd>This variable specifies the default audio server to contact if <i>-a</i> is not specified on the command line. If this variable is not set and the <i>-a</i> is not specified on the command line, <i>auphone</i> will attempt to connect to the audio server running on the X Window System display.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1), X(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>
