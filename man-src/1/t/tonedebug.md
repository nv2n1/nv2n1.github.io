---
title: "tonedebug(1)"
name: "tonedebug"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tonedebug/"
description: "tonedebug – Test parameters for the libvpb programmable tone detector"
---

<p>tonedebug – Test parameters for the libvpb programmable tone detector</p> <h2>SYNOPSIS</h2>
<pre><code>tonedebug [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tonedebug</b> utility assists with quickly testing tone detector parameters against the signals they are intended to detect. It has three main modes of operation for testing single <i>continuous</i> or <i>pulsed</i> tones, or for testing a set of tones specified in the environment.</p>
 <h2>OPTIONS</h2>
<p>The following common options apply for all modes:</p>
<dl> 
<dt><b>--card</b> number</dt> 
<dd>Explicitly select the card to test. Default is card 0.</dd> 
<dt><b>--port</b> number</dt> 
<dd>Explicitly select the port to test. Default is port 0 of the card being tested.</dd> 
<dt><b>-w</b> wavfile</dt> 
<dd>Specify a wav file to play the tones from. For OpenLine and OpenSwitch cards it should be played to an <i>FXO</i> port with no phone line connected, and the tone detector will process the reflected signal from the hybrid circuit. The OpenPCI cards have almost no echo from this circuit, but an on hook phone connected to an <i>FXS</i> port should produce a detectable echo signal.  </dd> 
<dt><b>-s</b> filename.c</dt> 
<dd>Writes out a C function that can be included in your own code to configure the tone generator with the settings being tested.  </dd>
</dl> <h3>Environment options</h3>
<p>To run <b>tonedebug</b> using the settings specified with the <b>VPB_TONE</b> environment variables, call it with the <b>-e</b> option. For example:</p>
<p> <br/> $ tonedebug -e --port 4 -w my.wav</p>
<p>Will use the enviroment settings to try and detect tones from my.wav played into port 4 of card 0. There are no other options specific to this mode.</p>
 <h3>Continuous tone options</h3>
<p>If passed the <b>-c</b> option, then the <b>tonedebug</b> utility will test parameters suitable for a continuous tone. For example:</p>
<p> <br/> $ tonedebug -c 425 100 2000 -w dialtone.wav -t dial</p>
<p>Will try to detect 2 seconds of 425Hz tone from dialtone.wav, played into port 0 of card 0. If it succeeds it will report a dial event. The following additional options may be used in this mode:</p>
<dl> 
<dt><b>-c</b> center-freq bandwidth duration</dt> 
<dd>Specifies the primary tone characteristics, its frequency and bandwidth in Hz. and its minimum duration in milliseconds.</dd> 
<dt><b>-d</b> center-freq2 bandwidth2</dt> 
<dd>Specifies the second tone of a multi-frequency tone.</dd> 
<dt><b>-q</b> twist</dt> 
<dd>Specifies the twist of a multi-frequency tone.</dd> 
<dt><b>-n</b> snr</dt> 
<dd>Specifies the acceptable signal to noise ratio, in dB.</dd> 
<dt><b>-t</b> dial | busy | ringback</dt> 
<dd>Specifies the name of a predefined tone to replace with the given settings.  </dd>
</dl> <h3>Pulsed tone options</h3>
<p>The <b>-p</b> options will enable testing for pulsed tones. In addition to the common options and the options for continuous tones, the following options are supported in this mode:</p>
<dl> 
<dt><b>-p</b> center-freq bandwidth on-time</dt> 
<dd>Specifies the primary tone characteristics, its frequency and bandwidth in Hz. and its 'on' time in milliseconds.</dd> 
<dt><b>-off off-time</b></dt> 
<dd>The 'off' time of the pulse in milliseconds.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tonetrain</b>(1)</p>
 <h2>BUGS</h2>
<p>We rely on an echo from the hardware to feed the signal into the tone detector. This should be fixed to feed it in directly at some stage in the future.</p>
 <h2>AUTHOR</h2>
<p>Ron Lee, David Rowe, Voicetronix &lt;support@voicetronix.com.au&gt;</p>
<p>This manual page was written by Ron &lt;ron@debian.org&gt;, for the Debian project (but may be used by others).</p>
