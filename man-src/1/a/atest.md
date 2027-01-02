---
title: "atest(1)"
name: "atest"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atest/"
description: "atest – Decode AX.25 frames from an audio file."
---

<p>atest – Decode AX.25 frames from an audio file.</p>

 <h2>SYNOPSIS</h2>
<p>atest [ options ] wav-file-in</p><p>wav-file-in is a WAV format audio file.</p><h2>DESCRIPTION</h2>
<p><b>atest</b> is a test application which decodes AX.25 frames from an audio recording. This provides an easy way to test Dire Wolf decoding performance much quicker than normal real-time.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-B </b><i>n</i></dt> 
<dd>Data rate in bits/sec. Standard values are 300, 1200, 2400, 4800, 9600.</dd>
</dl> <p>300 bps defaults to AFSK tones of 1600 &amp; 1800.</p><p>1200 bps uses AFSK tones of 1200 &amp; 2200.</p>
<p>2400 bps uses QPSK based on V.26 standard.</p>
<p>4800 bps uses 8PSK based on V.27 standard.</p>
<p>9600 bps and up uses K9NG/G3RUH standard.</p>
<p>AIS for ship Automatic Identification System.</p>
<p>EAS for Emergency Alert System (EAS) Specific Area Message Encoding (SAME).</p> 
<dl> 
<dt><b>-g </b></dt> 
<dd>Force G3RUH modem regardless of data rate.  </dd> 
<dt><b>-j </b></dt> 
<dd>2400 bps QPSK compatible with Dire Wolf &lt;= 1.5.  </dd> 
<dt><b>-J </b></dt> 
<dd>2400 bps QPSK compatible with MFJ-2400.  </dd> 
<dt><b>-D </b><i>n</i></dt> 
<dd>Divide audio sample rate by n.  </dd> 
<dt><b>-h </b></dt> 
<dd>Print frame contents as hexadecimal bytes.  </dd> 
<dt><b>-F </b><i>n</i></dt> 
<dd>Amount of effort to try fixing frames with an invalid CRC. 0 (default) = consider only correct frames. 1 = Try to fix only a single bit. more = Try modifying more bits to get a good CRC.  </dd> 
<dt><b>-L </b></dt> 
<dd>Error if Less than this number decoded.  </dd> 
<dt><b>-G </b></dt> 
<dd>Error if Greater than this number decoded.  </dd> 
<dt><b>-P </b><i>m</i></dt> 
<dd>Select the demodulator type such as D (default for 300 bps), E+ (default for 1200 bps), PQRS for 2400 bps, etc.    </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>gen_packets -o test1.wav</b></p>
<p><b>atest test1.wav</b></p>
<p><b>gen_packets -B 300 -o test3.wav</b></p>
<p><b>atest -B 300 test3.wav</b></p>
<p><b>gen_packets -B 9600 -o test9.wav</b></p>
<p><b>atest -B 9600 test9.wav</b></p>

<p>This generates and decodes 3 test files with 1200, 300, and 9600 bits per second.</p>
<p><b>atest 02_Track_2.wav</b></p>
<p><b>atest -P E- 02_Track_2.wav</b></p>
<p><b>atest -F 1 02_Track_2.wav</b></p>
<p><b>atest -P E- -F 1 02_Track_2.wav</b></p>

<p>Try different combinations of options to compare decoding performance.</p> <h2>SEE ALSO</h2>
<p>More detailed information is in the PDF files at https://github.com/wb2osz/direwolf/tree/master/doc/.</p>
<p>Applications in this package: aclients, atest, cm108, decode_aprs, direwolf, gen_packets, kissutil, ll2utm, log2gpx, text2tt, tt2text, utm2ll</p>
