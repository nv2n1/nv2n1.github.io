---
title: "sreview-transcribe(1)"
name: "sreview-transcribe"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-transcribe/"
description: "sreview-transcribe – create transcriptions from the \"sreview-transcode\" output"
---

<p>sreview-transcribe – create transcriptions from the &quot;sreview-transcode&quot; output</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-transcribe TALKID</code></pre><h2>DESCRIPTION</h2>
<p>&quot;sreview-transcribe&quot; performs the following actions:</p>
<ul> <li>Look up the talk with id TALKID in the database.</li> <li>Run openai-whisper on the video file, outputting a .vtt (WebVTT) file.</li>
</ul>
<dl> 
<dt>dbistring</dt> 
<dd>The DBI string used to connect to the database.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;sreview-cut&quot;, &quot;sreview-transcode&quot;, &quot;sreview-skip&quot;, &quot;sreview-config&quot;</p>
