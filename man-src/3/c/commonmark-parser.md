---
title: "CommonMark::Parser(3)"
name: "commonmark-parser"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commonmark-parser/"
description: "CommonMark::Parser – Push parser interface"
---

<p>CommonMark::Parser – Push parser interface</p> <h2>SYNOPSIS</h2>
<pre><code>    my $parser = CommonMark::Parser-&gt;new;
    $parser-&gt;feed($string);
    $parser-&gt;feed($another_string);
    my $doc = $parser-&gt;finish;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CommonMark::Parser&quot; provides a push parser interface to parse CommonMark documents.</p> <h3>new</h3>
<pre>   my $parser = CommonMark::Parser-&gt;new( [$options] );
</pre>
<p>Creates a parser object. $options is a bit field containing the parser options. It defaults to zero (&quot;OPT_DEFAULT&quot;). See &quot;Parser options&quot; in CommonMark.</p> <h3>feed</h3>
<pre>    $parser-&gt;feed($string);
</pre>
<p>Feeds a part of the input Markdown to the parser.</p> <h3>finish</h3>
<pre>    my $doc = $parser-&gt;finish;
</pre>
<p>Parses a CommonMark document from the strings added with &quot;feed&quot; returning the CommonMark::Node of the document root.</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (C) by Nick Wellnhofer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
