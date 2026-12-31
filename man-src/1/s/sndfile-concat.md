---

title: "sndfile-concat(1)"
name: "sndfile-concat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-concat/"
description: "sndfile-concat – concatenate audio data from two or more audio files"
---

<p><code>sndfile-concat</code> – concatenate audio data from two or more audio files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndfile-concat</code></td> <td><var>infile1</var> <var>infile2</var> <var>...</var> <var>outfile</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sndfile-concat</code> generates a new output file by concatenating the audio data of two or more input files. The encoding of the output file is the encoding used in <var>infile1</var>. Audio data from the subsequent files are converted to this encoding. The only restriction is that the files must have the same number of channels. The output file is overwritten if it already exists.</p> <h2>EXIT STATUS</h2>
<p>The <code>sndfile-concat</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="http://libsndfile.github.io/libsndfile/">http://libsndfile.github.io/libsndfile/</a></p> <h2>AUTHORS</h2>
<p>Erik de Castro Lopo &lt;<a href="mailto:erikd@mega-nerd.com">erikd@mega-nerd.com</a>&gt;</p>
