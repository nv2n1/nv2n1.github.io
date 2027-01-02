---
title: "ExplicateUTF8(1)"
name: "explicateutf8"
section: "1"
letter: "e"
url: "/docs/linux/man/1-explicateutf8/"
description: "ExplicateUTF8 – Explain the status of a sequence of bytes as a UTF8 encoding"
---

<p>ExplicateUTF8 – Explain the status of a sequence of bytes as a UTF8 encoding</p> <h2>SYNOPSIS</h2>
<pre><code>ExplicateUTF8 ((-o &lt;byte offset&gt;) &lt;file name&gt;)</code></pre><h2>DESCRIPTION</h2>
<p><i>ExplicateUTF8</i> examines its input and determines whether it begins with a valid UTF8 Unicode sequence. If the sequence is invalid, it explains why. If the sequence is valid, it explains why the sequence is valid, gives the equivalent UTF-32 code, and explains how this value was computed.</p>
<p>If no input file name is supplied, <i>ExplicateUTF8</i> reads from the standard input.</p> <h2>COMMAND LINE FLAGS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-o &lt;byte offset&gt;</dt> 
<dd>Skip the first &lt;byte offset&gt; bytes of the input.</dd> 
<dt>-v</dt> 
<dd>Print version information.</dd>
</dl> <h2>REFERENCES</h2>
<p>Unicode Standard, version 4.1</p> <h2>AUTHOR</h2>
<p>Bill Poser <br/> billposer@alum.mit.edu</p> <h2>LICENSE</h2>
<p>GNU General Public License</p>
