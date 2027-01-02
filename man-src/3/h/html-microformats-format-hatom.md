---
title: "HTML::Microformats::Format::hAtom(3)"
name: "html-microformats-format-hatom"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hatom/"
description: "HTML::Microformats::Format::hAtom – the hAtom microformat"
---

<p>HTML::Microformats::Format::hAtom – the hAtom microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hAtom;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @feeds   = HTML::Microformats::Format::hAtom-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $feed (@feeds)
 {
   foreach my $entry ($feed-&gt;get_entry)
   {
     print $entry-&gt;get_link . "\n";
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hAtom inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Method</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;to_atom&quot; <p>This method exports the data as an XML file containing an Atom &lt;feed&gt;. It requires XML::Atom::FromOWL to work, and will throw an error at run-time if it's not available.</p> </dd>
</dl> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hAtom supports hAtom as described at &lt;http://microformats.org/wiki/hatom&gt;, with the following additions:</p>
<ul> <li>Embedded rel-enclosure microformat <p>hAtom entries may use rel-enclosure to specify entry enclosures.</p> </li> <li>Threading support <p>An entry may use rel=&quot;in-reply-to&quot; to indicate another entry or a document that this entry is considered a reply to.</p> <p>An entry may use class=&quot;replies hfeed&quot; to provide an hAtom feed of responses to it.</p> </li>
</ul> <h2>RDF OUTPUT</h2>
<p>Data is returned using Henry Story's AtomOWL vocabulary (&lt;http://bblfish.net/work/atom-owl/2006-06-06/#&gt;), Toby Inkster's AtomOWL extensions (&lt;http://buzzword.org.uk/rdf/atomix#&gt;) and the IANA registered relationship URIs (&lt;http://www.iana.org/assignments/relation/&gt;).</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats, HTML::Microformats::Format::hEntry, HTML::Microformats::Format::hNews.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
