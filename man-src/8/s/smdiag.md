---
title: "smdiag(8)"
name: "smdiag"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smdiag/"
description: "smdiag – Linux soundcard packet radio modem driver diagnostics utility"
---

<p>smdiag – Linux soundcard packet radio modem driver diagnostics utility</p> <h2>SYNOPSIS</h2>
<pre><code>smdiag [-i device] [-d display] [ -ce ]</code></pre><h2>DESCRIPTION</h2>
<p><b>smdiag</b> may help to adjust the audio levels of the soundcard modem driver, as well as to control the quality of the radio link. It may either display an oscilloscope like view of the input signal, or display an eye diagram. The display may be gated with DCD, i.e. only updated if the modem detects a data carrier.</p>
 <h2>OPTIONS</h2>
<p><b>smdiag</b> accepts the following options:</p>

<dl> 
<dt><b>-i</b></dt> 
<dd>The <i>device</i> argument specifies the soundcard modem device which should be configured or interrogated. It will usually have the following form: <i>sm[0-3].</i></dd> 
<dt><b>-d</b></dt> 
<dd>sets the address of the X server to display the window.</dd> 
<dt><b>-h</b></dt> 
<dd>display an overview of the available command line parameters and exit.</dd> 
<dt><b>-c</b></dt> 
<dd>toggle the carrier gating of the display.</dd> 
<dt><b>-e</b></dt> 
<dd>display an eye diagram (overlay of the synchronized demodulator output) instead of an oscilloscope view of the input signal.  </dd>
</dl> <h2>KEYS</h2>
<dl> 
<dt><b>C</b></dt> 
<dd>clears the window</dd> 
<dt><b>D</b></dt> 
<dd>toggles the DCD gating.</dd> 
<dt><b>E</b></dt> 
<dd>displays an eye diagram</dd> 
<dt><b>I</b></dt> 
<dd>displays the input signal</dd> 
<dt><b>Q</b></dt> 
<dd>quits <i>smdiag</i>  </dd>
</dl> <h2>BUGS</h2>
<p><b>smdiag</b> Reacts sluggishly to keypresses. The window size is fixed. For speed reasons, two square root operations per sample are not implemented in the AFSK 1200 baud modes. The eye diagram for the AFSK 1200 baud mode is therefore distorted.</p>
 <h2>SEE ALSO</h2>
<p><b>smmixer</b> (8), <b>sethdlc</b> (8), linux/drivers/net/soundmodem.c</p>
 <h2>AUTHOR</h2>
<p>smdiag was written by Thomas Sailer (t.sailer@alumni.ethz.ch).</p>
