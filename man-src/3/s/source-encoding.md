---
title: "source::encoding(3)"
name: "source-encoding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-source-encoding/"
description: "source::encoding – Declare Perl source code encoding"
---

<p>source::encoding -- Declare Perl source code encoding</p> <h2>SYNOPSIS</h2>
<pre><code> use source::encoding 'ascii';
 use source::encoding 'utf8';
 no source::encoding;</code></pre><h2>DESCRIPTION</h2>
<p>These days, Perl code either generally contains only ASCII characters with &quot;\x{}&quot; and similar escapes to represent non-ASCII, or &quot;use utf8&quot; is used to indicate that the source code itself contains characters encoded as UTF-8.</p>
<p>That means that a character in the source code not meeting these criteria is often a typographical error. This pragma is used to tell Perl to raise an error when this happens.</p>
<p>&quot;use source::encoding 'utf8'&quot; is a synonym for &quot;use utf8&quot;. They may be used interchangeably.</p>
<p>&quot;use source::encoding 'ascii'&quot; turns off any UTF-8 expectations, and raises a fatal error if any character within its scope in the input source code is not ASCII (or ASCII-equivalent on EBCDIC systems).</p>
<p>&quot;no source::encoding&quot; turns off any UTF-8/ASCII expectations for the remainder of its scope. The meaning of non-ASCII characters is then undefined.</p>
<p>&quot;use source::encoding 'ascii'&quot; is automatically enabled within the lexical scope of a &quot;use v5.41.0&quot; or higher.</p> <h2>SEE ALSO</h2>
<p>utf8</p>
