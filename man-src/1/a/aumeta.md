---
title: "aumeta(1)"
name: "aumeta"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aumeta/"
description: "aumeta – move seek index and adjust metadata of audio files"
---

<p>aumeta – move seek index and adjust metadata of audio files</p> <h2>Syntax</h2>
<p>aumeta [<b>-n</b>] [<b>-G</b> <i>genre</i>] [<b>-N</b> <i>tracknum</i>] [<b>-a</b> <i>artist</i>] [<b>-d</b> <i>iso8601date</i>] [<b>-l</b> <i>album</i>] [<b>-m</b> <i>key</i><b>=</b><i>value</i>] [<b>-t</b> <i>title</i>]</p> <h2>Description</h2>
<p>aumeta will utilize ffmpeg to reorder the seek index to the front to facilitate streaming, and, optionally, rewrite metadata in audio files.</p>
<p>The tool has only been tested with MPEG-4 and Ogg-Opus containers; it is not working with MP3 (will be a no-op).</p> <h2>Options</h2>
<dl> 
<dt><b>-G</b> <i>string</i></dt> 
<dd>Set the genre in the metadata section to the given value.</dd> 
<dt><b>-N</b> <i>number</i></dt> 
<dd>Set the track number in the metadata.</dd> 
<dt><b>-a</b> <i>string</i></dt> 
<dd>Set the artist name in the metadata.</dd> 
<dt><b>-d</b> <i>yyyy-mm-dd</i></dt> 
<dd>Set the datestamp in the metadata.</dd> 
<dt><b>-l</b> <i>string</i></dt> 
<dd>Set the album name in the metadata.</dd> 
<dt><b>-m</b> <i>key</i><b>=</b><i>value</i></dt> 
<dd>Set an arbitrary key/value pair in the metadata.</dd> 
<dt><b>-n</b></dt> 
<dd>Remove any video content found in the file.</dd> 
<dt><b>-t</b> <i>string</i></dt> 
<dd>Set the track title in the metadata.</dd>
</dl> <h2>See also</h2>
<p><b>hxtools</b>(7), <b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1)</p>
