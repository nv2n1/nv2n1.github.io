---
title: "AuInputTrack(3)"
name: "auinputtrack"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auinputtrack/"
description: "AuInputTrack – input track structure"
---

<p><b>AuInputTrack</b> - input track structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef struct _AuInputTrack <br/> { <br/> unsigned char <i>element_num</i>; <br/> unsigned char <i>track</i>; <br/> }<b>AuInputTrack</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>element_num</i></dt> 
<dd>Specifies the index of the element to supply the audio data for this track.</dd> 
<dt><i>track</i></dt> 
<dd>Specifies the track number.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuInputTrack</b> is used by bundle elements to define what tracks from what elements to access.</p>
<p>Use <b>AuMakeInputTrack</b> to initialize an <b>AuInputTrack</b> structure.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
