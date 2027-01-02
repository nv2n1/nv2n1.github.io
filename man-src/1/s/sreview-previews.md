---
title: "sreview-previews(1)"
name: "sreview-previews"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sreview-previews/"
description: "sreview-previews – create previews from the \"sreview-cut\" output"
---

<p>sreview-previews – create previews from the &quot;sreview-cut&quot; output</p> <h2>SYNOPSIS</h2>
<pre><code>sreview-previews TALKID</code></pre><h2>DESCRIPTION</h2>
<p>&quot;sreview-previews&quot; performs the following actions:</p>
<ul> <li>Look up the talk with id TALKID in the database.</li> <li>Verify if the codecs in the pre, main, and post videos as produced by sreview-cut are HTML5-compatible. If they are, copy them to a MP4 or WebM container from the Matroska one.</li> <li>If they are not, convert them to the &quot;vp8_lq&quot; profile</li> <li>Update the database to set the current talk's &quot;progress&quot; field to &quot;done&quot;.</li>
</ul> <h2>CONFIGURATION</h2>
<p>&quot;sreview-previews&quot; considers the following configuration values:</p>
<dl> 
<dt>dbistring</dt> 
<dd>The DBI string used to connect to the database.</dd> 
<dt>pubdir</dt> 
<dd>The directory in which to find the output of &quot;sreview-cut&quot;, and in which to write the previews</dd>
</dl> <h2>SEE ALSO</h2>
<p>&quot;sreview-cut&quot;, &quot;sreview-transcode&quot;, &quot;sreview-skip&quot;, &quot;sreview-config&quot;</p>
