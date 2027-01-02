---
title: "bd_splice(1)"
name: "bd_splice"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bd_splice/"
description: "bdsplice – Find and splice BD disc clips together into destination file"
---

<p>bdsplice – Find and splice BD disc clips together into destination file</p> <h2>SYNOPSIS</h2>
<pre><code>bdsplice -t title [-c first[-last]] [-k keyfile] [-a angle] &lt;bd path&gt; [dest]</code></pre><h2>DESCRIPTION</h2>
<p><i>bdsplice</i> <b>-p</b> playlist [-c first[-last]] [-k keyfile] [-a angle] &lt;bd path&gt; [dest]</p> <h3>Summary:</h3>
<dl> 
 
<dd>Given a title or playlist number and Blu-Ray directory tree, find the clips that compose the movie and splice them together in the destination file</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>t N</dt> 
<dd>- Index of title to splice. First title is 1.</dd> 
<dt>p N</dt> 
<dd>- Playlist to splice.</dd> 
<dt>a N</dt> 
<dd>- Angle. First angle is 1.</dd> 
<dt>c N or N-M</dt> 
<dd>- Chapter or chapter range. First chapter is 1.</dd> 
<dt>k keyfile</dt> 
<dd>- AACS keyfile path.</dd> 
<dt>&lt;bd path&gt;</dt> 
<dd>- Path to root of Blu-Ray directory tree.</dd> 
<dt>[dest]</dt> 
<dd>- Destination of spliced clips. stdout if not specified.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Vasyl Gello.</p>
