---
title: "smmixer(8)"
name: "smmixer"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smmixer/"
description: "smmixer – get/set Linux soundcard packet radio modem driver mixer"
---

<p>smmixer – get/set Linux soundcard packet radio modem driver mixer</p> <h2>SYNOPSIS</h2>
<pre><code>smmixer [-i device] [ params ]</code></pre><h2>DESCRIPTION</h2>
<p><b>smmixer</b> displays and/or sets the input source and input and output levels of a soundcard modem port.</p>
 <h2>OPTIONS</h2>
<p><b>smmixer</b> accepts the following option:</p>

<dl> 
<dt><b>-i</b></dt> 
<dd>The <i>device</i> argument specifies the soundcard modem device which should be configured or interrogated. It will usually have the following form: <i>sm[0-3].</i>  </dd>
</dl> <h2>PARAMETERS</h2>
<p>The <b>AD1848 (WSS)</b> mixer accepts the following parameters:</p>
<dl> 
<dt><b>ol=val</b></dt> 
<dd>sets the level of the left output to the specified value. Legal values are from -100..0dB.</dd> 
<dt><b>or=val</b></dt> 
<dd>sets the level of the right output to the specified value. Legal values are from -100..0dB.</dd> 
<dt><b>o=val</b></dt> 
<dd>sets the level of both outputs to the specified value. Legal values are from -100..0dB.</dd> 
<dt><b>il=val</b></dt> 
<dd>sets the level of the left input to the specified value. Legal values are from 0..43dB.</dd> 
<dt><b>ir=val</b></dt> 
<dd>sets the level of the right input to the specified value. Legal values are from 0..43dB.</dd> 
<dt><b>i=val</b></dt> 
<dd>sets the level of both inputs to the specified value. Legal values are from 0..43dB.</dd> 
<dt><b>sl=val</b></dt> 
<dd>sets the source of the left input to the specified value. Legal values are <i>line, aux1, mic</i> or <i>dac.</i></dd> 
<dt><b>sr=val</b></dt> 
<dd>sets the source of the right input to the specified value. Legal values are <i>line, aux1, mic</i> or <i>dac.</i></dd> 
<dt><b>s=val</b></dt> 
<dd>sets the source of both inputs to the specified value. Legal values are <i>line, aux1, mic</i> or <i>dac.</i> <p> <br/> The <b>CT1335 (SB2.x)</b> mixer accepts the following parameter:</p> </dd> 
<dt><b>o=val</b></dt> 
<dd>sets the output level to the specified value. Legal values are from -46..0dB. <p> <br/> The <b>CT1345 (SBPro)</b> mixer accepts the following parameters:</p> </dd> 
<dt><b>ol=val</b></dt> 
<dd>sets the level of the left output to the specified value. Legal values are from -46..0dB.</dd> 
<dt><b>or=val</b></dt> 
<dd>sets the level of the right output to the specified value. Legal values are from -46..0dB.</dd> 
<dt><b>o=val</b></dt> 
<dd>sets the level of both outputs to the specified value. Legal values are from -46..0dB.</dd> 
<dt><b>s=val</b></dt> 
<dd>sets the input source to the specified value. Legal values are <i>mic, cd</i> or <i>line.</i> <p> <br/> The <b>CT1745 (SB16, SB32 AWE)</b> mixer accepts the following parameters:</p> </dd> 
<dt><b>ol=val</b></dt> 
<dd>sets the level of the left output to the specified value. Legal values are from -62..18dB.</dd> 
<dt><b>or=val</b></dt> 
<dd>sets the level of the right output to the specified value. Legal values are from -62..18dB.</dd> 
<dt><b>o=val</b></dt> 
<dd>sets the level of both outputs to the specified value. Legal values are from -62..18dB.</dd> 
<dt><b>il=val</b></dt> 
<dd>sets the level of the left input to the specified value. Legal values are from -62..18dB.</dd> 
<dt><b>ir=val</b></dt> 
<dd>sets the level of the right input to the specified value. Legal values are from -62..18dB.</dd> 
<dt><b>i=val</b></dt> 
<dd>sets the level of both inputs to the specified value. Legal values are from -62..18dB.</dd> 
<dt><b>s=val</b></dt> 
<dd>enables the specified value as a source. Legal values are <i>line, line.l, line.r, midi, midi.l, midi.r, cd, cd.l, cd.r</i> or <i>mic.</i>  </dd>
</dl> <h2>CONSIDERATIONS</h2>
<p>It is important that the audio levels of your radio match those of the soundcard. To help achieve this, use the <i>smdiag</i> utility.</p>
<p>This utility can only be used after the interface is started up, i.e. after ifconfig sm? up.</p>
<p>The sound driver and the soundcard modem driver are mutually exclusive, i.e. they cannot both access the same soundcard at the same time. Even worse, the sound driver reserves the soundcard as soon as it gets loaded. The souncard modem driver however reserves the card only when the interface is started, i.e. during ifconfig if up.</p>
<p>9600 baud may not currently work on SoundBlaster cards with DSP revision 4.x, i.e. SB16 and SB32 AWE. This is because they seem to not be fully backwards compatible.</p>
 <h2>SEE ALSO</h2>
<p><b>smdiag</b> (8), <b>sethdlc</b> (8), linux/drivers/net/soundmodem.c</p>
 <h2>AUTHOR</h2>
<p>smmixer was written by Thomas Sailer (t.sailer@alumni.ethz.ch).</p>
