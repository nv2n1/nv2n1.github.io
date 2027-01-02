---
title: "measerl(1)"
name: "measerl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-measerl/"
description: "measerl – Measure the echo-return loss on Voicetronix telephony hardware"
---

<p>measerl – Measure the echo-return loss on Voicetronix telephony hardware</p> <h2>SYNOPSIS</h2>
<pre><code>measerl [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>measerl</b> utility tests the echo-return loss on the phone line. For hardware that supports it, it can scan through bybrid balance register settings to help establish a lower ERL. Having a lower ERL improves DTMF cutthrough and audio quality. The software echo cancellation needs at least -6dB before it can make a difference.</p>
<p><i>FXS</i> (station) ports should perform this test using the --nohook option with the handset already off hook and the microphone muted.</p>
<p><i>FXO</i> (trunk) ports will answer to an incoming call.</p>
<p>A series of tones will be played down the line to determine the ERL in several parts of the audio spectrum. You should avoid creating any other noise on the line while this test is running, or the results may be skewed.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>--help, -?</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--card</b> number</dt> 
<dd>Explicitly select the card to test. Default is card 0.</dd> 
<dt><b>--port</b> number</dt> 
<dd>Explicitly select the port to test. Default is port 0 of the card being tested.</dd> 
<dt><b>--nohook</b></dt> 
<dd>Use this option for testing station (FXS) ports.</dd> 
<dt><b>--offhook</b></dt> 
<dd>Take an FXO port off hook immediately. Don't wait for an incoming ring.</dd> 
<dt><b>--bal1</b> value</dt> 
 
<dt><b>--bal2</b> value</dt> 
 
<dt><b>--bal3</b> value</dt> 
<dd>Set codec hybrid balance registers. Only for hardware which explicitly supports that.</dd> 
<dt><b>--ec</b></dt> 
<dd>Enable the echo canceller.</dd> 
<dt><b>--pg</b> gain</dt> 
<dd>Set codec play gain. Values may range from -12.0 to 12.0.</dd> 
<dt><b>--rg</b> gain</dt> 
<dd>Set codec record gain. Values may range from -12.0 to 12.0.</dd> 
<dt><b>--dial</b> port</dt> 
<dd>Dial out another port on the same card.</dd> 
<dt><b>--dial</b> port number</dt> 
<dd>Dial <i>number</i> from <i>port</i> on the same card.</dd> 
<dt><b>--scan</b> file start end step</dt> 
<dd>Scan the hybrid balance register settings from <i>start</i> to <i>end</i> in increments of <i>step</i>, recording the results to <i>file</i>. Only for hardware that explicitly permits setting these registers. Valid values for the start and end are in the range 0 - 255.</dd> 
<dt><b>--autoscan</b></dt> 
<dd>Automatically scan the codec balance values.</dd> 
<dt><b>--handset</b></dt> 
<dd>Proto handset mode.</dd> 
<dt><b>--loop</b></dt> 
<dd>Enable software loopback.</dd> 
<dt><b>--hostecho</b></dt> 
<dd>Enable the host based echo canceller.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vpbecho</b>(1), <b>ringstat</b>(1)</p> <h2>AUTHOR</h2>
<p>Ron Lee, Peter Wintulich, David Rowe, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
