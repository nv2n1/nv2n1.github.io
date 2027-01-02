---
title: "HTML::Microformats::Format::hRecipe(3)"
name: "html-microformats-format-hrecipe"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hrecipe/"
description: "HTML::Microformats::Format::hRecipe – the hRecipe microformat"
---

<p>HTML::Microformats::Format::hRecipe – the hRecipe microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hRecipe;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @recipes = HTML::Microformats::Format::hRecipe-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $recipe (@recipes)
 {
   print $recipe-&gt;get_summary . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hRecipe inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hRecipe supports hRecipe 0.23 as described at &lt;http://microformats.org/wiki/hrecipe&gt;.</p> <h2>RDF OUTPUT</h2>
<p>&lt;http://linkedrecipes.org/schema/&gt;, &lt;http://ontologi.es/hrecipe#&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
