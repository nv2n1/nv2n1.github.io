---
title: "SRU::Utils::XML(3)"
name: "sru-utils-xml"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sru-utils-xml/"
description: "SRU::Utils::XML – XML utility functions for SRU"
---

<p>SRU::Utils::XML – XML utility functions for SRU</p> <h2>SYNOPSIS</h2>
<pre><code>    use SRU::Utils::XML qw( escape );
    return escape( $text );</code></pre><h2>DESCRIPTION</h2>
<p>This is a set of utility functions for use with XML data.</p> <h2>METHODS</h2> <h3>element( $tag, $text )</h3>
<p>Creates an xml element named $tag containing escaped data ($text).</p> <h3>elementNoEscape( $tag, $text )</h3>
<p>Similar to &quot;element&quot;, except that $text is not escaped.</p> <h3>escape( $text )</h3>
<p>Does minimal escaping on $text.</p> <h3>stylesheet( $uri )</h3>
<p>A shortcut method to create an xml-stylesheet declaration.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Ed Summers.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
