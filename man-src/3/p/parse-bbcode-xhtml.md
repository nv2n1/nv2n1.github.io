---
title: "Parse::BBCode::XHTML(3)"
name: "parse-bbcode-xhtml"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-bbcode-xhtml/"
description: "Parse::BBCode::XHTML – Provides XHTML defaults for Parse::BBCode"
---

<p>Parse::BBCode::XHTML – Provides XHTML defaults for Parse::BBCode</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::BBCode::XHTML;
    my $p = Parse::BBCode::XHTML-&gt;new();
    my $code = 'some [b]b code[/b]';
    my $parsed = $p-&gt;render($code);</code></pre><h2>METHODS</h2>
<dl> 
<dt>defaults</dt> 
<dd>Returns a hash with default tags.  <pre>    b, i, u, img, url, email, size, color, list, *, quote, code
    </pre> </dd> 
<dt>default_escapes</dt> 
<dd>Returns a hash with escaping functions.  <pre>    html, uri, link, email, htmlcolor, num
    </pre> </dd> 
<dt>optional</dt> 
<dd>Returns a hash of optional tags.  <pre>    html
    </pre> </dd>
</dl>
