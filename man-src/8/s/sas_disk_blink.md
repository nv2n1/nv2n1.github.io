---
title: "sas_disk_blink(8)"
name: "sas_disk_blink"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sas_disk_blink/"
description: "sas_disk_blink – blink the LED on a SAS disk"
---

<p>sas_disk_blink – blink the LED on a SAS disk</p> <h2>SYNOPSIS</h2>
<pre><code>sas_disk_blink [--help] [--set NUM]
    [--verbose] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>This bash shell script attempts to blink the LED on the SAS disk referred to by <i>DEVICE</i>. By default the LED will blink for 30 seconds. This is meant to help identify which disk corresponds to a given <i>DEVICE</i>.</p>
<p>The script use the sdparm utility and manipulates the &quot;Ready LED Meaning&quot; (RLM) field in the Protocol specific port mode page in order to blink the LED.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-s</b>, <b>--set</b> <i>NUM</i></dt> 
<dd>when <i>NUM</i> is 0 then the RLM field is cleared. When <i>NUM</i> is 1 then the RLM field is set. When <i>NUM</i> &gt; 1 then the SAS disk LED is made to blink for <i>NUM</i> seconds. If this option is not given then the SAS disk LED is made to blink for 30 seconds.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level or verbosity.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of this script is 0 when it is successful. Otherwise the exit status is that of the last sdparm utility called. See the <a href="/docs/linux/man/8-sdparm/">sdparm</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by D. Gilbert</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2016 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sdparm (sdparm)</b></p>
