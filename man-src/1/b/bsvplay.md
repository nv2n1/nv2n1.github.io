---
title: "bsvplay(1)"
name: "bsvplay"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsvplay/"
description: "bsvplay – convert BASICA music data to PCM"
---

<p>bsvplay – convert BASICA music data to PCM</p> <h2>Syntax</h2>
<p><b>bsvplay</b> [<b>-i</b> <i>part</i>] [<b>-q</b> <i>part</i>] [<b>-r</b> <i>rate</i>] [<i>file</i>...] <b>| aplay -f dat -c 1</b></p> <h2>Description</h2>
<p>bsvplay will convert BASICA binary music data to linear 16-bit raw PCM. Normally, you will be wanting to pipe it into a raw PCM player like <b><a href="/docs/linux/man/1-aplay/">aplay</a></b>(1) to actually output it to a sound device. Consider lowring the system volume beforehand to avoid surprise loud output. Square waves contain odd harmonics and the total power is ~57% higher (1.95 dB). By default, bsvplay mix a square wave rendition with a sine wave rendition 1:1 to reduce the effect of odd harmonics and reduce the power.</p>
<p>Do note that the music data is embedded in BSV/EXE/COM files and needs to be manually located. It is usually very evident from a regular pattern in hexdumps.</p> <h2>Options</h2>
<dl> 
<dt><b>-q</b> <i>part</i></dt> 
<dd>Part to mix square waves in (default: 1.0)</dd> 
<dt><b>-i</b> <i>part</i></dt> 
<dd>Part to mix sine waves in (default: 1.0). If <b>-q2 -i1</b> is specified for example, the final PCM output will consist of 2/3*squarepcm + 1/3*sinpcm.</dd> 
<dt><b>-r</b> <i>rate</i></dt> 
<dd>PCM sample rate (default: 48000 Hz)</dd> 
<dt><b>--pianoman</b></dt> 
<dd>Assume the input is Pianoman MUS.</dd>
</dl> <h2>File format</h2>
<p>The BASICA format is defined 6-byte tuples of divisor, duration and pause.</p>

<pre>	struct bsv_insn {
		uint16_t divisor;
		uint16_t duration; /* in ticks */
		uint16_t af_pause; /* in ticks */
	};</pre>
<p>where divisor specifies the divisor value that it directly handed to the x86 PC speaker. The following formula holds:</p>

<pre>	frequency = 1193181 / divisor;</pre> <h2>See also</h2>
<p><b><a href="/docs/linux/man/1-aplay/">aplay</a></b>(1), <b>qplay</b>(1), <b>hxtools</b>(7)</p>
