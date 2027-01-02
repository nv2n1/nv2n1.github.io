---
title: "loudgain(1)"
name: "loudgain"
section: "1"
letter: "l"
url: "/docs/linux/man/1-loudgain/"
description: "loudgain – loudness normalizer based on the EBU R128 standard"
---

<p><b>loudgain</b> - loudness normalizer based on the EBU R128 standard</p> <h2>SYNOPSIS</h2>
<pre><code>loudgain [OPTIONS] FILES...</code></pre><h2>DESCRIPTION</h2>
<p><b>loudgain</b> is a loudness normalizer that scans music files and calculates loudness-normalized gain and loudness peak values according to the EBU R128 standard, and can optionally write ReplayGain-compatible metadata.</p>
<p>loudgain implements a subset of mp3gain's command-line options, which means that it can be used as a drop-in replacement in some situations.</p>
<p>loudgain will <i>not</i> modify the actual audio data, but instead just write ReplayGain <i>tags</i> if so requested. It is up to the player to interpret these. (In some players, you need to enable this feature.)</p>
<p>loudgain currently supports writing tags to the following file types: <br/> FLAC (.flac), Ogg (.ogg, .oga, .spx, .opus), MP2 (.mp2), MP3 (.mp3), MP4 (.mp4, .m4a), ASF/WMA (.asf, .wma), WavPack (.wv), APE (.ape).</p>
<p>Experimental, use with care: WAV (.wav), AIFF (.aiff, .aif, .snd).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show this help.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version number.</dd> 
<dt><b>-r, --track</b></dt> 
<dd>Calculate track gain only (default).</dd> 
<dt><b>-a, --album</b></dt> 
<dd>Calculate album gain (and track gain).</dd> 
<dt><b>-c, --clip</b></dt> 
<dd>Ignore clipping warnings.</dd> 
<dt><b>-k, --noclip</b></dt> 
<dd>Lower track/album gain to avoid clipping (&lt;= -1 dBTP).</dd> 
<dt><b>-K n, --maxtpl=n</b></dt> 
<dd>Avoid clipping; max. true peak level = n dBTP.</dd> 
<dt><b>-d n, --pregain=n</b></dt> 
<dd>Apply n dB/LU pre-gain value (-5 for -23 LUFS target).</dd> 
<dt><b>-s d, --tagmode=d</b></dt> 
<dd>Delete ReplayGain tags from files.</dd> 
<dt><b>-s i, --tagmode=i</b></dt> 
<dd>Write ReplayGain 2.0 tags to files. ID3v2 for MP2, MP3, WAV and AIFF; Vorbis Comments for FLAC, Ogg, Speex and Opus; iTunes-type metadata for MP4/M4A; WMA tags for ASF/WMA; APEv2 tags for WavPack.</dd> 
<dt><b>-s e, --tagmode=e</b></dt> 
<dd>like '-s i', plus extra tags (reference, ranges).</dd> 
<dt><b>-s l, --tagmode=l</b></dt> 
<dd>like '-s e', but LU units instead of dB.</dd> 
<dt><b>-s s, --tagmode=s</b></dt> 
<dd>Don't write ReplayGain tags (default).</dd> 
<dt><b>-L, --lowercase</b></dt> 
<dd>Force lowercase 'REPLAYGAIN_*' tags (MP2/MP3/MP4/ASF/WMA/WAV/AIFF only). This is non-standard, but sometimes needed.</dd> 
<dt><b>-S, --striptags</b></dt> 
<dd>Strip tag types other than ID3v2 from MP2/MP3 files (i.e. ID3v1, APEv2). Strip tag types other than APEv2 from WavPack/APE files (i.e. ID3v1).</dd> 
<dt><b>-I 3, --id3v2version=3</b></dt> 
<dd>Write ID3v2.3 tags to MP2/MP3/WAV files.</dd> 
<dt><b>-I 4, --id3v2version=4</b></dt> 
<dd>Write ID3v2.4 tags to MP2/MP3/WAV files (default).</dd> 
<dt><b>-o, --output</b></dt> 
<dd>Database-friendly tab-delimited list output (mp3gain-compatible).</dd> 
<dt><b>-O, --output-new</b></dt> 
<dd>Database-friendly new format tab-delimited list output. Ideal for analysis of files if redirected to a CSV file.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Don't print scanning status messages.</dd>
</dl> <h2>RECOMMENDATIONS</h2>
<p>To give you a head start, here are my personal recommendations for being (almost) universally compatible.</p>
<p>Use loudgain on a »one album per folder« basis; standard RG2 settings but lowercase ReplayGain tags; clipping prevention on; strip obsolete tag types from MP3 and WavPack files; use ID3v2.3 for MP3s; store extended tags:</p>
<dl> 
 
<dd> <pre>$ loudgain -a -k -s e *.flac
$ loudgain -a -k -s e *.ogg
$ loudgain -I3 -S -L -a -k -s e *.mp3
$ loudgain -L -a -k -s e *.m4a
$ loudgain -a -k -s e *.opus
$ loudgain -L -a -k -s e *.wma
$ loudgain -I3 -L -a -k -s e *.wav
$ loudgain -I3 -L -a -k -s e *.aiff
$ loudgain -S -a -k -s e *.wv
$ loudgain -S -a -k -s e *.ape</pre> </dd> 
 

</dl>
<p>I've been happy with these settings for many years now. Your mileage may vary.</p>
<p>For easy mass-tagging, there is a bash script called <b>rgbpm</b> included with loudgain, which follows above recommendations. You can make a copy, put that into your personal <b>~/bin</b> folder and modify it to whatever <i>you</i> need.</p> <h2>BUGS</h2>
<p><b>loudgain</b> is maintained on GitHub. Please report all bugs to the issue tracker at https://github.com/Moonbase59/loudgain/issues.</p> <h2>AUTHORS</h2>
<p>Matthias C. Hormann <i>mhormann@gmx.de</i> <br/> Alessandro Ghedini <i>alessandro@ghedini.me</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019 Matthias C. Hormann <i>mhormann@gmx.de</i> (versions &gt; 0.1) <br/> Copyright (C) 2014 Alessandro Ghedini <i>alessandro@ghedini.me</i> (v0.1)</p>
<p>This program is released under the 2 clause BSD license.</p>
