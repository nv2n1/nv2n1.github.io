---

title: "sndfile-cmp(1)"
name: "sndfile-cmp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-cmp/"
description: "sndfile-cmp – compare two audio files"
---

<p><code>sndfile-cmp</code> – compare two audio files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndfile-cmp</code></td> <td><var>file1</var> <var>file2</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sndfile-cmp</code> compares the audio data of two sound files. For two files to compare as being the same, their channel counts, sample rate, audio data lengths and actual audio data must match. Other differences such as string metadata like song title, artist etc and their presence or absence are ignored.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>The audio data is the same.</dd> 
<dt>1</dt> 
<dd>The audio data differs.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="http://libsndfile.github.io/libsndfile/">http://libsndfile.github.io/libsndfile/</a></p> <h2>AUTHORS</h2>
<p>Conrad Parker &lt;<a href="mailto:conrad@metadecks.org">conrad@metadecks.org</a>&gt; <br/> Erik de Castro Lopo &lt;<a href="mailto:erikd@mega-nerd.com">erikd@mega-nerd.com</a>&gt;</p>
