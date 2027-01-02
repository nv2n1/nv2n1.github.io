---
title: "SoundAbbrevToFileFormat(3)"
name: "soundabbrevtofileformat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundabbrevtofileformat/"
description: "SoundAbbrevToFileFormat"
---

<h2><b>Name</b></h2>
<p><b>SoundAbbrevToFileFormat</b> - return a file format for a given name abbreviation string.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int SoundAbbrevToFileFormat(string)
char *string;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies an abbreviated audio file format name.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>SoundAbbrevToFileFormat</b> returns the file format named by <i>string</i> or -1 if <i>string</i> is not recognized.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundStringToFileFormat</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
