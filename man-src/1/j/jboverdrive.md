---
title: "jboverdrive(1)"
name: "jboverdrive"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jboverdrive/"
description: "jboverdrive – The B Preamp/Overdrive Emulator"
---

<p>jboverdrive – The B Preamp/Overdrive Emulator</p> <h2>SYNOPSIS</h2>
<pre><code>jboverdrive [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p>jboverdrive - the B Preamp/Overdrive Emulator</p>
<p>Utility to write audio peak data to stdout of file as plain text of JSON data.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help text</dd> 
<dt><b>-i</b>, <b>--input</b> &lt;portname&gt;</dt> 
<dd>Connect to JACK input port</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;portname&gt;</dt> 
<dd>Connect output to given JACK port</dd> 
<dt><b>-p</b>, <b>--parameter</b> &lt;key=value&gt;</dt> 
<dd>Specify initial effect parameter</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information</dd>
</dl>
<p>Effect parameters are all float values 0..1. Available keys and their default values are as follows:</p>
<dl> 
<dt>gainin:</dt> 
<dd>Input Gain = 0.3567</dd> 
<dt>bias:</dt> 
<dd>Bias = 0.87399</dd> 
<dt>feedback:</dt> 
<dd>Feedback = 0.5821</dd> 
<dt>sagtobias:</dt> 
<dd>Sag to Bias = 0.1880</dd> 
<dt>postfeed:</dt> 
<dd>Postdiff Feedback = 1.0</dd> 
<dt>globfeed:</dt> 
<dd>Global Feedback = 0.5826</dd> 
<dt>gainout:</dt> 
<dd>Output Gain = 0.07873</dd>
</dl> <h2>EXAMPLES</h2>
<p>jboverdrive <b>-i</b> system:capture_1 <b>-o</b> system:playback_1 <b>-p</b> bias=.5 <b>-p</b> feedback=0.9</p>
<p>jboverdrive <b>-i</b> system:capture_1 <b>-o</b> system:playback_1 <b>-O</b> 1234</p>
<p>oscsend localhost 1234 /boverdrive/bias f 0.9</p>
<p>oscsend localhost 1234 /boverdrive/gainout f 0.3</p>
<p>oscsend localhost 1234 /boverdrive/quit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;robin@gareus.org&gt;. <br/> Website and manual: &lt;https://github.com/x42/setbfree&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2004 Fredrik Kilander &lt;fk@dsv.su.se&gt; <br/> Copyright © 2012 Robin Gareus &lt;robin@gareus.org&gt;</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
