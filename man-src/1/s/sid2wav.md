---
title: "sid2wav(1)"
name: "sid2wav"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sid2wav/"
description: "sid2wav – output wav files out of sid files"
---

<p>sid2wav – output wav files out of sid files</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>sid2wav</b> [<b>-commands</b>] &lt;<b>datafile</b>&gt;|- [<b>outputfile</b>]</dt> 

</dl><h2>DESCRIPTION</h2>
<p>Sid2wav is a synthetic waveform generator from sid files, named after the Sound Interface Chip found in Commodore 64 personal computers. With this tool, one can 'convert' sid files to wav ones that popular music players like XMMS can play. Note that you don't have to convert sid files just to listen them, sidplay can play it for you just as it would sound on a real C64. Also, XMMS has an input plugin to play sid files directly. The use is that you may convert sid tunes to wav and later to any compressed format like Ogg or MP3 for users lacking sidplay. Other use would be to convert files to wav for audio CD creation.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>gives help on usage.</dd> 
<dt><b>-f&lt;num&gt;</b></dt> 
<dd>set frequency in Hz (default: 44100).</dd> 
<dt><b>-16</b></dt> 
<dd>16-bit (default: 8-bit)</dd> 
<dt><b>-s</b></dt> 
<dd>stereo (default: mono).</dd> 
<dt><b>-ss</b></dt> 
<dd>enable stereo surround.</dd> 
<dt><b>-u</b></dt> 
<dd>au output (8000Hz mono 8-bit u-law).</dd> 
<dt><b>-o</b><i>&lt;num&gt;</i></dt> 
<dd>set song number (default: preset).</dd> 
<dt><b>-a</b></dt> 
<dd>improve PlaySID compatibility (not recommended).</dd> 
<dt><b>-a2</b></dt> 
<dd>transparent ROM memory mode (overrides -a).</dd> 
<dt><b>-n</b></dt> 
<dd>enable NTSC-clock speed for VBI tunes (not recommended).</dd> 
<dt><b>-nf</b></dt> 
<dd>no SID filter emulation.</dd> 
<dt><b>-ns</b></dt> 
<dd>MOS 8580 waveforms (default: MOS 6581).</dd> 
<dt><b>-m</b><i>&lt;num&gt;</i></dt> 
<dd>mute voices out of 1,2,3,4 (default: none). Example: -m13 (voices 1 and 3 off).</dd> 
<dt><b>-t</b><i>&lt;num&gt;</i></dt> 
<dd>set seconds to play (default: 60).</dd> 
<dt><b>-b&lt;num&gt;</b></dt> 
<dd>skip first &lt;num&gt; seconds into the song (default: 0).</dd> 
<dt><b>-fin</b><i>&lt;num&gt;</i></dt> 
<dd>fade-in time in seconds (default: 0).</dd> 
<dt><b>-fout</b><i>&lt;num&gt;</i></dt> 
<dd>fade-out time in seconds (default: 2).</dd>
</dl> <h2>SEE ALSO</h2>
<p>sidplay(1), xmms (1).</p> <h2>AUTHORS</h2>
<p>Michael Schwendt &lt;sidplay@geocities.com&gt; <br/> Adam Lorentzon &lt;d93-alo@nada.kth.se&gt;</p>
<p>This manpage was written for the Debian GNU/Linux system by Laszlo 'GCS' Boszormenyi &lt;gcs@lsc.hu&gt; (but may be used by others).</p>
