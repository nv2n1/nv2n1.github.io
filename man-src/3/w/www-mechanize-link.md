---
title: "WWW::Mechanize::Link(3)"
name: "www-mechanize-link"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-link/"
description: "WWW::Mechanize::Link – Link object for WWW::Mechanize"
---

<p>WWW::Mechanize::Link – Link object for WWW::Mechanize</p> <h2>VERSION</h2>
<p>version 2.22</p> <h2>SYNOPSIS</h2>
<pre><code>Link object to encapsulate all the stuff that Mech needs but nobody wants to deal with as an array.</code></pre><h2>Constructor</h2> <h3><b>new()</b></h3>
<pre>    my $link = WWW::Mechanize::Link-&gt;new( {
        url  =&gt; $url,
        text =&gt; $text,
        name =&gt; $name,
        tag  =&gt; $tag,
        base =&gt; $base,
        attr =&gt; $attr_href,
    } );
</pre>
<p>For compatibility, this older interface is also supported:</p>

<pre> new( $url, $text, $name, $tag, $base, $attr_href )
</pre>
<p>Creates and returns a new &quot;WWW::Mechanize::Link&quot; object.</p> <h2>Accessors</h2> <h3>$link-&gt;<b>url()</b></h3>
<p>URL from the link</p> <h3>$link-&gt;<b>text()</b></h3>
<p>Text of the link</p> <h3>$link-&gt;<b>name()</b></h3>
<p>NAME attribute from the source tag, if any.</p> <h3>$link-&gt;<b>tag()</b></h3>
<p>Tag name (one of: &quot;a&quot;, &quot;area&quot;, &quot;frame&quot;, &quot;iframe&quot; or &quot;meta&quot;).</p> <h3>$link-&gt;<b>base()</b></h3>
<p>Base URL to which the links are relative.</p> <h3>$link-&gt;<b>attrs()</b></h3>
<p>Returns hash ref of all the attributes and attribute values in the tag.</p> <h3>$link-&gt;<b>URI()</b></h3>
<p>Returns the URL as a URI::URL object.</p> <h3>$link-&gt;<b>url_abs()</b></h3>
<p>Returns a URI::URL object for the absolute form of the string.</p> <h2>SEE ALSO</h2>
<p>WWW::Mechanize and WWW::Mechanize::Image</p> <h2>AUTHOR</h2>
<p>Andy Lester &lt;andy at petdance.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Andy Lester.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
