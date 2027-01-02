---
title: "Parse::BBCode::Markdown(3)"
name: "parse-bbcode-markdown"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-bbcode-markdown/"
description: "Parse::BBCode::Markdown – Provides Markdown defaults for Parse::BBCode"
---

<p>Parse::BBCode::Markdown – Provides Markdown defaults for Parse::BBCode</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::BBCode::Markdown;
    my $p = Parse::BBCode::Markdown-&gt;new();
    my $code = 'some [b]b code[/b]';
    my $parsed = $p-&gt;render($code);</code></pre><h2>DESCRIPTION</h2>
<p>This module is experimental and subject to change.</p> <h2>METHODS</h2>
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
