---

title: "sndfile-deinterleave(1)"
name: "sndfile-deinterleave"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-deinterleave/"
description: "sndfile-interleave, sndfile-deinterleave – convert mono files into a multi-channel file and vice versa"
---

<p><code>sndfile-interleave</code>, <code>sndfile-deinterleave</code> – convert mono files into a multi-channel file and vice versa</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndfile-interleave</code></td> <td><var>input1</var> <var>input2</var> <var>...</var> <code>-o</code> <var>output</var></td> </tr>
</table><table> <tr> <td><code>sndfile-deinterleave</code></td> <td><var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sndfile-interleave</code> creates a multi-channel file taking audio data from two or more mono files as individual channels. The format of the output file is determined by its filename suffix. The audio parameters of the output file will be made so that the format can accommodate each of the mono inputs; for example, the samplerate will be the maximal samplerate occurring in the inputs. The output file will be overwritten if it already exists.</p>
<p><code>sndfile-deinterleave</code> creates two or more mono files from a multi-channel audio file, containing data from the individual channels. The names of the resulting mono files are of the form “name_XY.suf” where <i>name</i> and <i>suf</i> are the basename and suffix of the original file. If any file of such name already exists, it will be overwritten. Apart from the number of channels, the audio format of the resulting mono files is the same as that of the original file.</p> <h2>EXIT STATUS</h2>
<p>The <code>sndfile-interleave</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Merge a mono OGG file and a mono FLAC file into a stereo WAV file:</p> <pre>$ sndfile-interleave left.ogg right.flac -o stereo.wav</pre> <p>Split a multi-channel into individual mono files:</p> <pre>$ sndfile-deinterleave multi.wav
Input file : multi
Output files :
    multi_00.wav
    multi_01.wav
    multi_02.wav
    multi_03.wav</pre> <h2>SEE ALSO</h2>
<p><a href="http://libsndfile.github.io/libsndfile/">http://libsndfile.github.io/libsndfile/</a></p> <h2>AUTHORS</h2>
<p>Erik de Castro Lopo &lt;<a href="mailto:erikd@mega-nerd.com">erikd@mega-nerd.com</a>&gt;</p>
