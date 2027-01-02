---
title: "Parse::BBCode::HTML(3)"
name: "parse-bbcode-html"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-bbcode-html/"
description: "Parse::BBCode::HTML – Provides HTML defaults for Parse::BBCode"
---

<p>Parse::BBCode::HTML – Provides HTML defaults for Parse::BBCode</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::BBCode;
    # my $p = Parse::BBCode-&gt;new();
    my $p = Parse::BBCode-&gt;new({
        tags =&gt; {
            Parse::BBCode::HTML-&gt;defaults,
            # add your own tags here if needed
        },
        escapes =&gt; {
            Parse::BBCode::HTML-&gt;default_escapes,
            # add your own escapes here if needed
        },
    });
    my $code = 'some [b]b code[/b]';
    my $parsed = $p-&gt;render($code);</code></pre><h2>METHODS</h2>
<dl> 
<dt>defaults</dt> 
<dd>Returns a hash with default tags.  <pre>    b, i, u, img, url, email, size, color, list, *, quote, code
    </pre> </dd> 
<dt>default_escapes</dt> 
<dd>Returns a hash with escaping functions. These are:  <pre>    html, uri, link, email, htmlcolor, num
    </pre> </dd> 
<dt>optional</dt> 
<dd>Returns a hash of optional tags. These are:  <pre>    html
    </pre> </dd>
</dl>
