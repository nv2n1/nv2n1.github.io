---
title: "HTML::Microformats::Format::species(3)"
name: "html-microformats-format-species"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-species/"
description: "HTML::Microformats::Format::species – the species microformat"
---

<p>HTML::Microformats::Format::species – the species microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hCard;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @objects = HTML::Microformats::Format::species-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $species (@objects)
 {
   print $species-&gt;get_binomial . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::species inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>The species documentation at &lt;http://microformats.org/wiki/species&gt; is very sketchy. This module aims to be roughly compatible with the implementation of species in the Operator extension for Firefox, and data published by the BBC and Wikipedia. Here are some brief notes on how is has been impemented:</p>
<ul> <li>The root class name is 'biota'.</li> <li>Important properties are 'vernacular' (alias 'common-name', 'cname' or 'fn'), 'binomial', 'trinomial', 'authority'.</li> <li>Also recognised are 'class', 'division', 'family', 'genus', 'kingdom', 'order', 'phylum', 'species' and various other ranks.</li> <li>Because some of these property names are fairly generic, you can alternatively use them in a prefixed form: 'taxo-class', 'taxo-division', etc.</li> <li>If an element with class 'biota' has no recognised properties within it, the entire contents of the element are taken to be a binomial name. This allows for very simple markup:  <pre>  &lt;i class=&quot;biota&quot;&gt;Homo sapiens&lt;/i&gt;
    </pre> </li> <li>The meaning of some terminology differs when used by botanists and zoologists. You can add the class 'botany' or 'zoology' to the root element to clarify your usage. e.g.  <pre>  &lt;i class=&quot;biota zoology&quot;&gt;Homo sapiens&lt;/i&gt;
    </pre> </li>
</ul>
<p>An example:</p>

<pre>  &lt;span class=&quot;biota zoology&quot;&gt;
    &lt;i class=&quot;binomial&quot;&gt;
      &lt;span class=&quot;genus&quot;&gt;Homo&lt;/span&gt;
      &lt;span class=&quot;species&quot;&gt;sapiens&lt;/span&gt;
      &lt;span class=&quot;subspecies&quot;&gt;sapiens&lt;/span&gt;
    &lt;/i&gt;
    (&lt;span class=&quot;authority&quot;&gt;Linnaeus, 1758&lt;/span&gt;)
    a.k.a. &lt;span class=&quot;vernacular&quot;&gt;Humans&lt;/span&gt;
  &lt;/span&gt;
</pre> <h2>RDF OUTPUT</h2>
<p>RDF output uses the Biological Taxonomy Vocabulary 0.2 (&lt;http://purl.org/NET/biol/ns#&gt;).</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
