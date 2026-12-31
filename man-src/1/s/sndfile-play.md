---

title: "sndfile-play(1)"
name: "sndfile-play"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-play/"
description: "sndfile-play – play a sound file"
---

<p><code>sndfile-play</code> – play a sound file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndfile-play</code></td> <td><var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sndfile-play</code> plays one or more sound files on various operating systems using standard audio output APIs. The following table summarizes which audio API is used where:</p>

<dl> 
<dt>Linux</dt> 
<dd>ALSA or OSS</dd> 
<dt>OpenBSD</dt> 
<dd>sndio</dd> 
<dt>FreeBSD</dt> 
<dd>/dev/dsp (OSS)</dd> 
<dt>NetBSD</dt> 
<dd>/dev/audio</dd> 
<dt>Solaris</dt> 
<dd>/dev/audio</dd> 
<dt>MacOSX 10.6</dt> 
<dd>CoreAudio</dd> 
<dt>MacOSX 10.7</dt> 
<dd>AudioToolbox</dd> 
<dt>Win32</dt> 
<dd>waveOut</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="http://libsndfile.github.io/libsndfile/">http://libsndfile.github.io/libsndfile/</a></p> <h2>AUTHORS</h2>
<p>Erik de Castro Lopo &lt;<a href="mailto:erikd@mega-nerd.com">erikd@mega-nerd.com</a>&gt;</p>
