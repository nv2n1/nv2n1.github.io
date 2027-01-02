---
title: "hxunent(1)"
name: "hxunent"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxunent/"
description: "hxunent – replace HTML predefined character entities by UTF-8"
---

<p>hxunent – replace HTML predefined character entities by UTF-8</p> <h2>SYNOPSIS</h2>
<pre><code>hxunent [ -b ] [ -f ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxunent</b> command reads the <i>file</i> (or standard input) and copies it to standard output with &amp;-entities by their equivalent character (encoded as UTF-8). E.g., &amp;quot; is replaced by &quot; and &amp;lt; is replaced by &lt;.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>The five builtin entities of XML (&amp;lt; &amp;gt; &amp;quot; &amp;apos; &amp;amp;) are not replaced but copied unchanged. This is necessary if the output has to be valid XML or SGML.</dd> 
<dt><b>-f</b></dt> 
<dd>This option changes how unknown entities or lone ampersands are handled. Normally they are copied unchanged, but this option tries to &quot;fix&quot; them by replacing ampersands by &amp;amp;. Often such stray ampersands are the result of copy and paste of URLs into a document and then this option indeed fixes them and makes the document valid.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The program's exit value is 0 if all went well, otherwise:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>The input couldn't be read (file not found, file not readable...)</dd> 
<dt><b>2</b></dt> 
<dd>Wrong command line arguments.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>xml2asc</b>(1), <b>UTF-8</b> (RFC 2279)</p> <h2>BUGS</h2>
<p>The program assumes entities are as defined by HTML. It doesn't read a document's DTD to find the actual definitions in use in a document. With <b>-f</b>, it will even remove all entities that are not HTML entities.</p>
