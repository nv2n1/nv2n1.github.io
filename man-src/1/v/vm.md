---
title: "vm(1)"
name: "vm"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vm/"
description: "vm – VoiceModem is the program for handling the voice modem functionality from shell scripts"
---

<p>vm – VoiceModem is the program for handling the voice modem functionality from shell scripts</p> <h2>ACTIONS</h2>
<dl> 
<dt>beep <i>options</i> <b>[&lt;frequency</b> [&lt;length in 0.001sec&gt;]]&gt;</dt> 
 
<dt>diagnostics <i>options</i> <b>device name (e.g. ttyS2</b></dt> 
 
<dt>dial <i>options</i> <b>phone number</b></dt> 
 
<dt>help</dt> 
 
<dt>play <i>options</i> <b>[&lt;file names</b>]+&gt;</dt> 
 
<dt>record <i>options</i> <b>file name</b></dt> 
 
<dt>shell <i>options</i> <b>[&lt;shell script</b> [shell options]]&gt;</dt> 
 
<dt>wait <i>options</i> <b>[&lt;time in seconds</b>]&gt;</dt> 
 
<dt>devicetest</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c n</b> use compression type <b>n</b></dt> 
 
<dt><b>-d n</b> set i/o device</dt> 
 
<dt><b>-t, -m, -i, -e, -s, -H</b> equals to -d &lt;2,3,4,5,6,7&gt;</dt> 
 
<dt><b>-l s</b> set device string (e.g. -l ttyS2:ttyC0)</dt> 
 
<dt><b>-v</b> verbose output</dt> 
 
<dt><b>-w</b> use off / on hook signal from local handset to start and stop recording</dt> 
 
<dt><b>-x n</b> set debug level</dt> 
 
<dt><b>-L n</b> set maximum recording length in sec</dt> 
 
<dt><b>-P</b> print first DTMF tone on stdout and exit</dt> 
 
<dt><b>-R</b> read and print DTMF string on stdout and exit</dt> 
 
<dt><b>-S s</b> set default shell for shell scripts (e.g. -S /bin/sh)</dt> 
 
<dt><b>-T n</b> set silence timeout in 0.1sec</dt> 
 
<dt><b>-V n</b> set silence threshold to &lt;n&gt; (0-100%%)</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>vgetty</b>(1)</p>
