---
title: "KinoSearch1::Store::InvIndex(3)"
name: "kinosearch1-store-invindex"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-store-invindex/"
description: "KinoSearch1::Store::InvIndex – inverted index"
---

<p>KinoSearch1::Store::InvIndex – inverted index</p> <h2>SYNOPSIS</h2>
<pre><code>    # abstract base class</code></pre><h2>DESCRIPTION</h2>
<p>An InvIndex is an abstract representation of an inverted index, KinoSearch1's core data structure. The archetypal implementation of an invindex, FSInvIndex, is a single directory holding a collection of files. However, to allow alternative implementations such as RAMInvIndex, i/o and file manipulation are abstracted out rather than executed directly by KinoSearch1's classes.</p>
<p>A &quot;file&quot; within an invindex might be a real file -- or it might be a ram file, or eventually a database record, etc. Similarly, &quot;$invindex-&gt;delete_file($filename)&quot; might delete a file from the file system, or a key-value pair from a hash, or something else.</p> <h2>SEE ALSO</h2>
<p>KinoSearch1::Docs::FileFormat</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
