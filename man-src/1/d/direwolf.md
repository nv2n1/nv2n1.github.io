---
title: "direwolf(1)"
name: "direwolf"
section: "1"
letter: "d"
url: "/docs/linux/man/1-direwolf/"
description: "direwolf – Soundcard TNC for packet radio."
---

<p>direwolf – Soundcard TNC for packet radio.</p>

 <h2>SYNOPSIS</h2>
<p>direwolf [ options ] [ - | udp:9999 ]</p><p>The first audio channel can be streamed thru stdin or a UDP port. This is typically used with an SDR receiver.</p><h2>DESCRIPTION</h2>
<p><b>direwolf</b> is a software &quot;soundcard&quot; modem/TNC and APRS encoder/decoder. It can be used stand-alone to receive APRS messages, as a digipeater, APRStt gateway, or Internet Gateway (IGate). It can also be used as a virtual TNC for other applications such as APRSIS32, UI-View32, Xastir, APRS-TW, YAAC, UISS, Linux AX25, SARTrack, RMS Express, and many others.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>file</i></dt> 
<dd>Read configuration file from specified location rather than the default locations.  </dd> 
<dt><b>-l </b><i>logdir</i></dt> 
<dd>Generate daily log files in specified directory. Use &quot;.&quot; for current directory.  </dd> 
<dt><b>-L </b><i>logfile</i></dt> 
<dd>Generate single log file with fixed name.  </dd> 
<dt><b>-r </b><i>n</i></dt> 
<dd>Audio sample rate per second for first channel. Default 44100.  </dd> 
<dt><b>-n </b><i>n</i></dt> 
<dd>Number of audio channels for first device. 1 or 2. Default 1.  </dd> 
<dt><b>-b </b><i>n</i></dt> 
<dd>Audio sample size for first channel. 8 or 16. Default 16.  </dd> 
<dt><b>-B </b><i>n</i></dt> 
<dd>Data rate in bits/sec for first channel. Standard values are 300, 1200, 2400, 4800, 9600.</dd>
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
<dd>Divide audio sample by n for first channel.  </dd> 
<dt><b>-X </b><i>n</i></dt> 
<dd>1 to enable FX.25 transmit. 16, 32, 64 for specific number of check bytes.  </dd> 
<dt><b>-I </b><i>n</i></dt> 
<dd>Enable IL2P transmit. n=1 is recommended. 0 uses weaker FEC.  </dd> 
<dt><b>-i </b><i>n</i></dt> 
<dd>Enable IL2P transmit, inverted polarity. n=1 is recommended. 0 uses weaker FEC.  </dd> 
<dt><b>-d </b><i>x</i></dt> 
<dd>Debug options. Specify one or more of the following in place of x.</dd>
</dl> <p>a = AGWPE network protocol client.</p><p>k = KISS serial port client.</p>
<p>n = Network KISS client.</p>
<p>u = Display non-ASCII text in hexadecimal.</p>
<p>p = Packet dump in hexadecimal.</p>
<p>g = GPS interface.</p>
<p>W = Waypoints for position or object reports.</p>
<p>t = Tracker beacon.</p>
<p>o = Output controls such as PTT and DCD.</p>
<p>i = IGate</p>
<p>h = Hamlib verbose level. Repeat for more.</p>
<p>m = Monitor heard station list.</p>
<p>f = Packet filtering.</p>
<p>x = FX.25 increase verbose level.</p>
<p>d = APRStt (DTMF to APRS object conversion).</p>
<p>2 = IL2P.</p> 
<dl> 
<dt><b>-q </b><i>x</i></dt> 
<dd>Quiet (suppress output). Specify one or more of the following in place of x.</dd>
</dl> <p>h = Heard line with the audio level.</p><p>d = Decoding of APRS packets.</p>
<p>x = Silence FX.25 information.</p> 
<dl> 
<dt><b>-t </b><i>n</i></dt> 
<dd>Text colors. 0=disabled. 1=default. 2,3,4,... alternatives. Use 9 to test compatibility with your terminal.   </dd> 
<dt><b>-p </b></dt> 
<dd>Enable pseudo terminal for KISS protocol.  </dd> 
<dt><b>-x </b></dt> 
<dd>Send Xmit level calibration tones.</dd>
</dl> <p>a = Alternating mark/space tones.</p><p>m = steady Mark tone (e.g. 1200 Hz)</p>
<p>s = steady Space tone (e.g. 2200 Hz)</p>
<p>p = selence (set Ptt only).</p>
<p>Optionally add a number to specify radio channel.</p> 
<dl> 
<dt><b>-u </b></dt> 
<dd>Print UTF-8 test string and exit.  </dd> 
<dt><b>-S </b></dt> 
<dd>Print Symbol tables and exit.  </dd> 
<dt><b>-a </b><i>n</i></dt> 
<dd>Report audio device statistics each n seconds.  </dd> 
<dt><b>-T </b><i>fmt</i></dt> 
<dd>Time stamp format for sent and received frames.  </dd> 
<dt><b>-e </b><i>ber</i></dt> 
<dd>Receive Bit Error Rate (BER), e.g. 1e-5  </dd>
</dl> <h2>EXAMPLES</h2>
<p>gqrx (2.3 and later) has the ability to send streaming audio through a UDP socket to another application for further processing. direwolf can listen over a UDP port with options like this:</p> <p>direwolf -n 1 -r 48000 -b 16 udp:7355</p> <p>Other SDR applications might produce audio on stdout so it is convenient to pipe into the next application. In this example, the final &quot;-&quot; means read from stdin.</p> <p>rtl_fm -f 144.39M -o 4 - | direwolf -n 1 -r 24000 -b 16 -</p> 
 <h2>SEE ALSO</h2>
<p>More detailed information is in the PDF files at https://github.com/wb2osz/direwolf/tree/master/doc/.</p>
<p>Applications in this package: aclients, atest, cm108, decode_aprs, direwolf, gen_packets, kissutil, ll2utm, log2gpx, text2tt, tt2text, utm2ll</p>
