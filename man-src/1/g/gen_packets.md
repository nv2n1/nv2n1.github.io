---
title: "gen_packets(1)"
name: "gen_packets"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gen_packets/"
description: "gen_packets – Generate audio file for AX.25 frames."
---

<p>gen_packets – Generate audio file for AX.25 frames.</p>

 <h2>SYNOPSIS</h2>
<p>gen_packets -o wav-file-out [ options ] [ text-file | - ]</p><p>wav-file-out is the result. The -o option is required.</p><p>text-file may contain AX.25 packets in the standard monitoring format. Use "-" to read from stdin. If not specified, a default builtin message will be used.</p><h2>DESCRIPTION</h2>
<p><b>gen_packets</b> is a test application which converts text to AX.25 audio for testing packet decoders.</p>
<p>It is very flexible allowing a wide range of audio sample rates, data speeds, and AFSK tones. It will even generate the scrambled signals commonly used for 9600 baud operation.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b><i>n</i></dt> 
<dd>Signal amplitude in range of 0-200%. Default 50. Note that 100% is corresponds to signal peaks of +/- 16383 so we have plenty of headroom to avoid saturation.  </dd> 
<dt><b>-b </b><i>n</i></dt> 
<dd>Bits / second for data. Default is 1200.  </dd> 
<dt><b>-B </b><i>n</i></dt> 
<dd>Data rate in bits/sec for first channel. Standard values are 300, 1200, 2400, 4800, 9600.</dd>
</dl> <p>300 bps defaults to AFSK tones of 1600 &amp; 1800.</p><p>1200 bps uses AFSK tones of 1200 &amp; 2200.</p>
<p>2400 bps uses QPSK based on V.26 standard.</p>
<p>4800 bps uses 8PSK based on V.27 standard.</p>
<p>9600 bps and up uses K9NG/G3RUH standard.</p>
<p>EAS for Emergency Alert System (EAS) Specific Area Message Encoding (SAME).</p> 
<dl> 
<dt><b>-g </b></dt> 
<dd>Force G3RUH modem regardless of data rate.  </dd> 
<dt><b>-j </b></dt> 
<dd>2400 bps QPSK compatible with Dire Wolf &lt;= 1.5.  </dd> 
<dt><b>-J </b></dt> 
<dd>2400 bps QPSK compatible with MFJ-2400.  </dd> 
<dt><b>-X </b><i>n</i></dt> 
<dd>1 to enable FX.25 transmit. 16, 32, 64 for specific number of check bytes.  </dd> 
<dt><b>-I </b><i>n</i></dt> 
<dd>Enable IL2P transmit. n=1 is recommended. 0 uses weaker FEC.  </dd> 
<dt><b>-i </b><i>n</i></dt> 
<dd>Enable IL2P transmit, inverted polarity. n=1 is recommended. 0 uses weaker FEC.   </dd> 
<dt><b>-m </b><i>n</i></dt> 
<dd>Mark frequency. Default is 1200.  </dd> 
<dt><b>-s </b><i>n</i></dt> 
<dd>Space frequency. Default is 2200.  </dd> 
<dt><b>-r </b><i>n</i></dt> 
<dd>Audio sample Rate. Default is 44100.  </dd> 
<dt><b>-n </b><i>n</i></dt> 
<dd>Generate specified number of frames with increasing noise. (For built-in message only.)  </dd> 
<dt><b>-o </b><i>file</i></dt> 
<dd>Send output to .wav file.  </dd> 
<dt><b>-8</b></dt> 
<dd>8 bit audio rather than 16.  </dd> 
<dt><b>-2</b></dt> 
<dd>2 channels of audio rather than 1.  </dd> 
<dt><b>-v</b><i>max[,incr]</i></dt> 
<dd>Variable speed with specified maximum error and optional increment.   </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>gen_packets -o x.wav</b></p>

<p>With all defaults, a built-in test message is generated with standard Bell 202 tones used for packet radio on ordinary VHF FM transceivers.</p>
<p><b>gen_packets -o x.wav -g -b 9600</b></p>
<p><b>gen_packets -o x.wav -B 9600</b></p>

<p>Both of these are equivalent. &quot;-B 9600&quot; automatically selects scrambled baseband rather than AFSK.</p>
<p><b>gen_packets -o x.wav -m 1600 -s 1800 -b 300</b></p>
<p><b>gen_packets -o x.wav -B 300</b></p>

<p>Both of these generate 200 Hz shift, 300 baud, suitable for HF SSB transceiver.</p>
<p><b>echo -n 'WB2OSZ&gt;WORLD:Hello, world!' | gen_packets -a 25 -o x.wav -</b></p>
<p><b>atest x.wav</b></p>

<p>Read message from stdin and put quarter volume sound into the file x.wav. Decode the sound file.</p> <h2>SEE ALSO</h2>
<p>More detailed information is in the PDF files at https://github.com/wb2osz/direwolf/tree/master/doc/.</p>
<p>Applications in this package: aclients, atest, cm108, decode_aprs, direwolf, gen_packets, kissutil, ll2utm, log2gpx, text2tt, tt2text, utm2ll</p>
