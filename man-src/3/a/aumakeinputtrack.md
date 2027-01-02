---
title: "AuMakeInputTrack(3)"
name: "aumakeinputtrack"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeinputtrack/"
description: "AuMakeInputTrack"
---

<h2><b>Name</b></h2>
<p><b>AuMakeInputTrack</b> - initialize an input track</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeInputTrack(track, element_num, track)
AuInputTrack *track; /* RETURN */
unsigned short element_num;
unsigned char track;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>track</i></dt> 
<dd>Returns the initialized input track.</dd> 
<dt><i>element_num</i></dt> 
<dd>Specifies the index of the element to supply the audio data for this track.</dd> 
<dt><i>track</i></dt> 
<dd>Specifies the track number.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeInputTrack</b> is used to initialize an <b>AuInputTrack</b> structure.</p>
<p><b>AuMakeImportTrack</b> is implemented as a macro.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
