---
title: "rgbpm(1)"
name: "rgbpm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rgbpm/"
description: "rgbpm – Folder-based loudness and beats per minute scanning"
---

<p><b>rgbpm</b> - Folder-based loudness and beats per minute scanning</p> <h2>SYNOPSIS</h2>
<pre><code>rgbpm [OPTIONS] FOLDER [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>rgbpm</b> assumes that each folder contains one music album, with all audio tracks in that folder being of the same file type.</p>
<p><b>rgbpm</b> will traverse from the given folder (or folders) to all sub-folders, adding the recommended ReplayGain 2.0 track and album tags to supported audio files.</p>
<p>If 'loudgain' is installed, <b>rgbpm</b> supports the following file types: <br/> - FLAC (.flac) <br/> - Ogg (.ogg, .oga, .spx, .opus) <br/> - MP2 (.mp2) <br/> - MP3 (.mp3) <br/> - MP4 (.mp4, .m4a) <br/> - ASF/WMA (.asf, .wma) <br/> - WavPack (.wv) <br/> - APE (.ape) <br/> - WAV (.wav) <br/> - AIFF (.aiff, .aif).</p>
<p>If 'bpm-calc' is installed, <b>rgbpm</b> will use it to calculate beats per minute, then tag the following file types: <br/> - MP2 (.mp2) <br/> - MP3 (.mp3) <br/> - FLAC (.flac).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show help.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version number of the script.</dd> 
<dt><b>-b</b></dt> 
<dd>Disable BPM calculation (and tagging).</dd>
</dl> <h2>BUGS</h2>
<p>The <b>rgbpm</b> script is maintained on GitHub as part of <b>loudgain</b>. Please report all bugs to the issue tracker at https://github.com/Moonbase59/loudgain/issues.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020 Hugh McMaster</p>
<p><b>rgbpm</b> is released under the 2-clause BSD license.</p>
