---
title: "mp3cue(1)"
name: "mp3cue"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mp3cue/"
description: "mp3cue – cut a MP3 file according to a CUE file"
---

<p><b>mp3cue</b> - cut a MP3 file according to a CUE file</p> <h2>SYNOPSIS</h2>
<pre><code>mp3cue -c cuefile mp3file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mp3cue</b> utility cuts a MP3 file <b>mp3file</b> containing multiple tracks according to a CUE file <b>cuefile.</b> The length and position of the single tracks is read from the CUE file, and new tracks are created accordingly. The tracks are named according to the artist and album information contained in the CUE file, and ID3 v2 tags are set accordingly. The MP3 file is not cut on frame boundary, but on ADU (autonomous data unit) boundary, thus avoiding glitches and cracks in the resulting MP3 files.</p>
 <h2>AUTHORS</h2>
<p>Manuel Odendahl &lt;manuel@bl0rg.net&gt;, Florian Wesch &lt;dividuum@bl0rg.net&gt;</p>
