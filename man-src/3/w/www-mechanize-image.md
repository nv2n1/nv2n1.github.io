---
title: "WWW::Mechanize::Image(3)"
name: "www-mechanize-image"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-image/"
description: "WWW::Mechanize::Image – Image object for WWW::Mechanize"
---

<p>WWW::Mechanize::Image – Image object for WWW::Mechanize</p> <h2>VERSION</h2>
<p>version 2.22</p> <h2>SYNOPSIS</h2>
<pre><code>Image object to encapsulate all the stuff that Mech needs</code></pre><h2>Constructor</h2> <h3><b>new()</b></h3>
<p>Creates and returns a new &quot;WWW::Mechanize::Image&quot; object.</p>

<pre>    my $image = WWW::Mechanize::Image-&gt;new( {
        url    =&gt; $url,
        base   =&gt; $base,
        tag    =&gt; $tag,
        name   =&gt; $name,     # From the INPUT tag
        height =&gt; $height,   # optional
        width  =&gt; $width,    # optional
        alt    =&gt; $alt,      # optional
        attrs  =&gt; $attr_ref, # optional
    } );
</pre> <h2>Accessors</h2> <h3>$image-&gt;<b>url()</b></h3>
<p>Image URL from the &quot;src&quot; attribute of the source tag.</p>
<p>May be &quot;undef&quot; if source tag has no &quot;src&quot; attribute.</p> <h3>$image-&gt;<b>base()</b></h3>
<p>Base URL to which the links are relative.</p> <h3>$image-&gt;<b>name()</b></h3>
<p>Name for the field from the NAME attribute, if any.</p> <h3>$image-&gt;<b>tag()</b></h3>
<p>Tag name (either &quot;image&quot; or &quot;input&quot;)</p> <h3>$image-&gt;<b>height()</b></h3>
<p>Image height</p> <h3>$image-&gt;<b>width()</b></h3>
<p>Image width</p> <h3>$image-&gt;<b>alt()</b></h3>
<p>ALT attribute from the source tag, if any.</p> <h3>$image-&gt;<b>attrs()</b></h3>
<p>Hash ref of all the attributes and attribute values in the tag.</p> <h3>$image-&gt;<b>URI()</b></h3>
<p>Returns the URL as a URI::URL object.</p> <h3>$image-&gt;<b>url_abs()</b></h3>
<p>Returns the URL as an absolute URL string.</p> <h2>SEE ALSO</h2>
<p>WWW::Mechanize and WWW::Mechanize::Link</p> <h2>AUTHOR</h2>
<p>Andy Lester &lt;andy at petdance.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Andy Lester.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
