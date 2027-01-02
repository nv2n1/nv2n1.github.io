---
title: "vdaaerl(1)"
name: "vdaaerl"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vdaaerl/"
description: "vdaaerl – Measure the echo-return loss on Voicetronix FXO telephony modules"
---

<p>vdaaerl – Measure the echo-return loss on Voicetronix FXO telephony modules</p> <h2>SYNOPSIS</h2>
<pre><code>vdaaerl [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vdaaerl</b> utility tests the echo-return from a telephone line connected to a Voicetronix FXO module, such as those used on the OpenPCI range of cards. It can scan all available impedance values to find the best match for a particular line.</p>
<p>It will wait for an incoming call on the port under test. The calling handset should have the <b>microphone well muted</b> for the duration of the test.</p>
<p>A series of tones will be played down the line to determine the ERL in several parts of the audio spectrum. You should avoid creating any other noise on the line while this test is running, or the results may be skewed.</p>
<p>If no <b>--impedance</b> is specified, and the <b>--scan</b> option is not used, then the default impedance value (based on the port's country selection) will be used.</p>
 <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>--help, -?</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--card</b> number</dt> 
<dd>Explicitly select the card to test. Default is card 0.</dd> 
<dt><b>--port</b> number</dt> 
<dd>Explicitly select the port to test. Default is port 0 of the card being tested.</dd> 
<dt><b>--impedance</b> number</dt> 
<dd>Test a particular impedance setting [0 - 15].</dd> 
<dt><b>--scan</b></dt> 
<dd>Test all available impedances.</dd> 
<dt><b>--playgain</b> db</dt> 
<dd>Set the hardware play gain. Values may range from -12.0 to 12.0.</dd> 
<dt><b>--recgain</b> db</dt> 
<dd>Set the hardware record gain. Values may range from -12.0 to 12.0.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>proslicerl</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Ron Lee, Peter Wintulich, David Rowe, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
