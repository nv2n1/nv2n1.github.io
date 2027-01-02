---
title: "Text::Hogan::Template(3)"
name: "text-hogan-template"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-hogan-template/"
description: "Text::Hogan::Template – represent and render compiled templates"
---

<p>Text::Hogan::Template – represent and render compiled templates</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>SYNOPSIS</h2>
<p>Use Text::Hogan::Compiler to create Template objects.</p><p>Then call render passing in a hashref for context.</p><pre><code>    use Text::Hogan::Compiler;
    my $template = Text::Hogan::Compiler-&gt;new-&gt;compile("Hello, {{name}}!");
    say $template-&gt;render({ name =&gt; $_ }) for (qw(Fred Wilma Barney Betty));</code></pre><p>Optionally takes a hashref of partials.</p><pre><code>    use Text::Hogan::Compiler;
    my $template = Text::Hogan::Compiler-&gt;new-&gt;compile("{{&gt;hello}}");
    say $template-&gt;render({ name =&gt; "Dino" }, { hello =&gt; "Hello, {{name}}!" });</code></pre><h2>AUTHORS</h2>
<p>Started out statement-for-statement copied from hogan.js by Twitter!</p>
<p>Initial translation by Alex Balhatchet (alex@balhatchet.net)</p>
<p>Further improvements from:</p>
<p>Ed Freyfogle Mohammad S Anwar Ricky Morse Jerrad Pierce Tom Hukins Tony Finch Yanick Champoux</p>
