---
title: "sidplay(1)"
name: "sidplay"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sidplay/"
description: "sidplay – Music player and C64 SID chip emulator"
---

<p>sidplay – Music player and C64 SID chip emulator</p> <h2>SYNOPSIS</h2>
<pre><code>sidplay options datafile |-</code></pre><h2>DESCRIPTION</h2>
<p><b>Sidplayer</b> is a music player program that emulates the the Sound Interface Device chip (MOS 6581, commonly called SID) and the Micro Processor Unit (MOS 6510), allowing you to play music files written for Commodore 64 on a modern computer.</p>
<p>All you need is audio hardware with average PCM waveform playback capabilities. A fast CPU and a 16-bit sound card are recommended for better performance and slightly better audio quality.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show summary of options</dd> 
<dt><b>-v</b></dt> 
<dd>verbose output</dd> 
<dt><b>-f </b><i>num</i><i></i></dt> 
<dd>set frequency in Hz (default: 22050)</dd> 
<dt><b>-o </b><i>num</i><i></i></dt> 
<dd>set song number (default: preset)</dd> 
<dt><b>-a</b></dt> 
<dd>strict PlaySID song compatibility (deprecated!)</dd> 
<dt><b>-a2</b></dt> 
<dd>bank switching mode (overrides -a)</dd> 
<dt><b>-16</b></dt> 
<dd>enable 16-bit sample mixing</dd> 
<dt><b>-s</b></dt> 
<dd>enable stereo playback</dd> 
<dt><b>-ss</b></dt> 
<dd>enable stereo surround</dd> 
<dt><b>-pc</b></dt> 
<dd>enable centered auto-panning (stereo only)</dd> 
<dt><b>-n</b></dt> 
<dd>set NTSC clock speed (default: PAL)</dd> 
<dt><b>-nf</b></dt> 
<dd>no SID filter emulation</dd> 
<dt><b>-ns</b></dt> 
<dd>MOS 8580 waveforms (default: MOS 6581)</dd> 
<dt><b>-c</b></dt> 
<dd>force song speed = clock speed (PAL/NTSC)</dd> 
<dt><b>-t </b><i>num</i><i></i></dt> 
<dd>set play time in [[h:]m:]s format</dd> 
<dt><b>-bn </b><i>num</i><i></i></dt> 
<dd>set number of audio buffer fragments to use</dd> 
<dt><b>-bs </b><i>num</i><i></i></dt> 
<dd>set size 2 num of audio buffer fragments</dd> 
<dt><b>-b </b><i>num</i><i></i></dt> 
<dd>set sample buffer size</dd>
</dl> <h2>SEE ALSO</h2>
<p>xsidplay (1).</p> <h2></h2> <h2>AUTHOR</h2>
<p>This manual page was written by Jarno Elonen (elonen@iki.fi) for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts and no Back-Cover Texts.</p>
