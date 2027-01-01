---
title: "sndfile-salvage(1)"
name: "sndfile-salvage"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sndfile-salvage/"
description: "sndfile-salvage – salvage audio data from WAV files longer than 4G"
---

<p><code>sndfile-salvage</code> – salvage audio data from WAV files longer than 4G</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndfile-salvage</code></td> <td><var>toolong.wav</var> <var>fixed64.wav</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Audio files using the WAV file container are inherently limited to 4G of data size fields in the WAV header being stored as unsigned 32bit integers. Many applications have trouble with these WAV files that are more the 4G in size. <code>sndfile-salvage</code> rewrites the WAV file into a W64 file with the same audio content. This file is overwritten if it already exists.</p> <h2>EXIT STATUS</h2>
<p>The <code>sndfile-salvage</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="http://libsndfile.github.io/libsndfile/">http://libsndfile.github.io/libsndfile/</a></p> <h2>AUTHORS</h2>
<p>Erik de Castro Lopo &lt;<a href="mailto:erikd@mega-nerd.com">erikd@mega-nerd.com</a>&gt;</p>
