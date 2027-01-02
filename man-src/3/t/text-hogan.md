---
title: "Text::Hogan(3)"
name: "text-hogan"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-hogan/"
description: "Text::Hogan – A mustache templating engine statement-for-statement cloned from hogan.js"
---

<p>Text::Hogan – A mustache templating engine statement-for-statement cloned from hogan.js</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>DESCRIPTION</h2>
<p>Text::Hogan is a statement-for-statement rewrite of hogan.js &lt;http://twitter.github.io/hogan.js/&gt; in Perl.</p>
<p>It is a mustache &lt;https://mustache.github.io/&gt; templating engine which supports pre-compilation of your templates into pure Perl code, which then renders very quickly.</p>
<p>It passes the full mustache spec &lt;https://github.com/mustache/spec&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Hogan::Compiler;
    my $text = "Hello, {{name}}!";
    my $compiler = Text::Hogan::Compiler-&gt;new;
    my $template = $compiler-&gt;compile($text);
    say $template-&gt;render({ name =&gt; "Alex" });</code></pre><p>See Text::Hogan::Compiler and Text::Hogan::Template for more details.</p><h2>TEMPLATE FORMAT</h2>
<p>The template format is documented in <b>mustache</b>(5) &lt;https://mustache.github.io/mustache.5.html&gt;.</p> <h2>SEE ALSO</h2> <h3>hogan.js</h3>
<p>hogan.js &lt;http://twitter.github.io/hogan.js/&gt; is the original library that Text::Hogan is based on. It was written and is maintained by Twitter. It runs on Node.js and pre-compiles templates to pure JavaScript.</p> <h3>Text::Caml</h3>
<p>Text::Caml supports searching for partials by file name, by default .caml but that can be configured.</p> <h3>Template::Mustache</h3>
<p>Template::Mustache is used by Dancer::Template::Mustache and Dancer2::Template::Mustache. It supports compile once, render many times, but does not allow dumping the compiled form to disk.</p> <h3>Mustache::Simple</h3>
<p>Mustache::Simple largely supports the Mustache spec, but skips the whitespace and decimal tests (its behaviour with decimals is the same as Text::Hogan with 'numeric_string_as_string' option enabled.) It supports passing objects with getters to the context hash, so that {{name}} can be rendered from $object-&gt;name if $object-&gt;can('name') returns true.</p> <h2>AUTHORS</h2>
<p>Started out statement-for-statement copied from hogan.js by Twitter!</p>
<p>Initial translation by Alex Balhatchet (alex@balhatchet.net)</p>
<p>Further improvements from:</p>
<p>Ed Freyfogle Mohammad S Anwar Ricky Morse Jerrad Pierce Tom Hukins Tony Finch Yanick Champoux</p>
