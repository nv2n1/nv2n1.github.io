---
title: "ataglist(1)"
name: "ataglist"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ataglist/"
description: "ataglist – print audio file metadata"
---

<p>ataglist – print audio file metadata</p> <h2>SYNOPSIS</h2>
<pre><code>ataglist FILE</code></pre><h2>OPTIONS AND ARGUMENTS</h2>
<p><i>ataglist</i> only takes one argument. An audio file to work on. All other arguments are ignored silently.</p> <h2>DESCRIPTION</h2>
<p><i>ataglist</i> transparently outputs tagname-tagvalue pairs in the following format:</p>

<pre> tag-name
 tag-value
</pre>
<p>It can be used to find out and use meta-information from audio files in shell scripts and the like.</p>
<p>Calling this program by hand is probably not that useful.</p> <h2>SEE ALSO</h2>
<p>&quot;<b>arename</b>(1)&quot;.</p> <h2>AUTHOR</h2>
<p>Frank Terbeck &lt;ft@bewatermyfriend.org&gt;,</p> <h2>LICENCE</h2>
<p>Same as listed in &quot;<b>arename</b>(1)&quot;.</p>
