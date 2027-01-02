---
title: "multimon(1)"
name: "multimon"
section: "1"
letter: "m"
url: "/docs/linux/man/1-multimon/"
description: "multimon – program to decode radio transmissions"
---

<p>multimon – program to decode radio transmissions</p> <h2>SYNOPSIS</h2>
<pre><code>multimon [options] [input_file]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>multimon</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>The <b>multimon</b> software can decode a variety of digital transmission modes commonly found on UHF radio. A standard PC soundcard is used to acquire the signal from a transceiver. The decoding is done completely in software. Currently, the following modes are supported:</p>
<dl> 
<dt> <br/> * AX.25</dt> 
<dd>o 1200 Baud AFSK <br/> o 2400 Baud AFSK (2 variants) <br/> o 4800 Baud HAPN <br/> o 9600 Baud FSK (G3RUH)</dd> 
<dt> <br/> * POCSAG</dt> 
<dd>o 512 Baud <br/> o 1200 Baud <br/> o 2400 Baud</dd> 
<dt> <br/> * Miscellaneous</dt> 
<dd>o DTMF <br/> o ZVEI <br/> o SCOPE</dd>
</dl>
<p>An arbitrary set of the above modes may run concurrently on the same input signal (provided the CPU power is sufficient), so you do not have to know in advance which mode is used. Note however that some modes might require modifications to the radio (especially the 9600 baud FSK and the POCSAG modes) to work properly.</p>
<p>AX.25 - Amateur Packet Radio protocol datagram format <br/> POCSAG (Post Office Code Standards Advisory Group) is a common paging transmission format. <br/> DTMF - Dual Tone Multi Frequency. Commonly used in in-band telephone dialing. <br/> ZVEI- The German Electrical and Electronic Manufacturers' Association - paging tone format. <br/> SCOPE - show samples in a rudimentary oscilloscope display on an X server.</p>
<p>Multimon does not decode Morse code signals.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t &lt;type&gt;</b></dt> 
<dd>input file type (any other type than raw requires sox) <br/> allowed types: raw aiff au hcom sf voc cdr dat smp wav maud vwe</dd> 
<dt><b>-a &lt;demod&gt;</b></dt> 
<dd>add demodulator</dd> 
<dt><b>-s &lt;demod&gt;</b></dt> 
<dd>subtract demodulator</dd> 
<dt><b>-v &lt;num&gt;</b></dt> 
<dd>verbosity level (0-10)</dd> 
<dt><b>-q</b></dt> 
<dd>quiet output messages</dd>
</dl>
<p>Where &lt;demod&gt; is one of: POCSAG512 POCSAG1200 POCSAG2400 EAS AFSK1200 AFSK2400 AFSK2400_2 HAPN4800 FSK9600 DTMF ZVEI SCOPE <br/> The -a and -s options may be given multiple times to specify the desired list of demodulators.</p> <h2>EXAMPLE</h2>
<p>Decode signal modulations from a sound file /tmp/message.wav without using a SCOPE display: <br/> multimon -s SCOPE -t wav /tmp/message.wav</p>
<p>With no input file specified, the program listens directly to the sound card using the /dev/dsp interface. So to decode (only) DTMF tones on the sound card input: <br/> multimon -a DTMF</p> <h2>NOTICE</h2>
<p>Please note that monitoring commercial services may be prohibited in some countries, this software should therefore only be used to monitor the amateur radio service.</p> <h2>SEE ALSO</h2>
<p><b>gen(1)</b> <b>http://www.qsl.net/kb9mwr/projects/pager/Two-Tone%20Pager%20Decoding%20Using%20Multimon.pdf</b></p> <h2>BUGS</h2>
<p>The DTMF and ZVEI decoders have more frequent spurious detection reports.</p> <h2>AUTHOR</h2>
<p>This manual page was written by A. Maitland Bottoms &lt;bottoms@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
