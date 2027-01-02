---
title: "Parse::BBCode::Text(3)"
name: "parse-bbcode-text"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-bbcode-text/"
description: "Parse::BBCode::Text – Provides plaintext defaults for Parse::BBCode"
---

<p>Parse::BBCode::Text – Provides plaintext defaults for Parse::BBCode</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::BBCode::Text;
    my $p = Parse::BBCode::Markdown-&gt;new();
    my $code = 'some [b]b code[/b]';
    my $plaintext = $p-&gt;render($code);</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to turn bbcode into minimal plaintext.</p> <h2>METHODS</h2>
<dl> 
<dt>defaults</dt> 
<dd>Returns a hash with default tags.  <pre>    b, i, u, img, url, email, size, color, list, *
    </pre> </dd> 
<dt>default_escapes</dt> 
<dd>Returns a hash with escaping functions.  <pre>    html, uri, link, email, htmlcolor, num
    </pre> </dd> 
<dt>optional</dt> 
<dd>Returns a hash of optional tags.  <pre>    html
    </pre> </dd>
</dl>
