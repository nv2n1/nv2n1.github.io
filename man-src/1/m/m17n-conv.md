---
title: "m17n-conv(1)"
name: "m17n-conv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m17n-conv/"
description: "m17n-conv – convert file code"
---

<p>m17n-conv – convert file code</p> <h2>SYNOPSIS</h2>
<pre><code>m17n-conv [ OPTION ... ] [ INFILE [ OUTFILE ] ]</code></pre><h2>DESCRIPTION</h2>
<p>Convert encoding of given files from one to another.</p>
<p>If INFILE is omitted, the input is taken from standard input. If OUTFILE is omitted, the output written to standard output.</p>
<p>The following OPTIONs are available.</p>
<dl> 
<dt>•</dt> 
<dd>-f FROMCODE</dd>
</dl>
<p>FROMCODE is the encoding of INFILE (defaults to UTF-8).</p>
<dl> 
<dt>•</dt> 
<dd>-t TOCODE</dd>
</dl>
<p>TOCODE is the encoding of OUTFILE (defaults to UTF-8).</p>
<dl> 
<dt>•</dt> 
<dd>-k</dd>
</dl>
<p>Do not stop conversion on error.</p>
<dl> 
<dt>•</dt> 
<dd>-s</dd>
</dl>
<p>Suppress warnings.</p>
<dl> 
<dt>•</dt> 
<dd>-v</dd>
</dl>
<p>Print progress information.</p>
<dl> 
<dt>•</dt> 
<dd>-l</dd>
</dl>
<p>List available encodings.</p>
<dl> 
<dt>•</dt> 
<dd>--version</dd>
</dl>
<p>Print version number.</p>
<dl> 
<dt>•</dt> 
<dd>-h, --help</dd>
</dl>
<p>Print this message.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
