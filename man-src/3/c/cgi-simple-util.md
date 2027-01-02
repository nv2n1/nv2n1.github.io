---
title: "CGI::Simple::Util(3)"
name: "cgi-simple-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgi-simple-util/"
description: "CGI::Simple::Util – Internal utilities used by CGI::Simple module"
---

<p>CGI::Simple::Util – Internal utilities used by CGI::Simple module</p> <h2>SYNOPSIS</h2>
<pre><code>    $escaped     = escapeHTML('In HTML you need to escape &lt; &gt; " and &amp; chars');
    $unescaped   = unescapeHTML('&amp;lt;&amp;gt;&amp;quot;&amp;amp;');
    $url_encoded = escape($string);
    $decoded     = unescape($url_encoded);</code></pre><h2>DESCRIPTION</h2>
<p>CGI::Simple::Util contains essentially non public subroutines used by CGI::Simple. There are HTML and URL escape and unescape routines that may be of some use.</p>
<p>An internal object is used to store a number of system specific details to enable the escape routines to be accurate.</p> <h2>AUTHOR INFORMATION</h2>
<p>Original version copyright 1995-1998, Lincoln D. Stein. All rights reserved. Originally copyright 2001 Dr James Freeman &lt;jfreeman@tassie.net.au&gt; This release by Andy Armstrong &lt;andy@hexten.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Address bug reports and comments to: andy@hexten.net</p> <h2>SEE ALSO</h2>
<p>CGI::Simple</p>
