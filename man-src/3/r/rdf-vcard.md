---
title: "RDF::vCard(3)"
name: "rdf-vcard"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-vcard/"
description: "RDF::vCard – convert between RDF and vCard"
---

<p>RDF::vCard – convert between RDF and vCard</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::vCard;
 use RDF::TrineShortcuts qw(rdf_string);
 
 my $input    = "http://example.com/contact-data.rdf";
 my $exporter = RDF::vCard::Exporter-&gt;new;
 
 my $data     = join '', $exporter-&gt;export_cards($input);
 print $data; # vCard 3.0 data
 
 my $importer = RDF::vCard::Importer-&gt;new;
 $importer-&gt;import_string($data);
 print rdf_string($importer-&gt;model =&gt; 'RDFXML');</code></pre><h2>DESCRIPTION</h2>
<p>This module doesn't do anything itself; it just loads RDF::vCard::Exporter and RDF::vCard::Importer for you.</p> <h3>RDF::vCard::Exporter</h3>
<p>RDF::vCard::Exporter takes some RDF using the W3C's vCard vocabulary, and outputs RDF::vCard::Entity objects.</p> <h3>RDF::vCard::Importer</h3>
<p>RDF::vCard::Importer does the reverse.</p> <h3>RDF::vCard::Entity</h3>
<p>An RDF::vCard::Entity objects is an individual vCard. It overloads stringification, so just treat it like a string.</p> <h3>RDF::vCard::Entity::WithXmlSupport</h3>
<p>RDF::vCard::Entity::WithXmlSupport is a subclass of RDF::vCard::Entity, with a &quot;to_xml&quot; method. It requires XML::LibXML to be installed and working. The importer and exporter will try to create these if possible.</p> <h3>RDF::vCard::Line</h3>
<p>RDF::vCard::Line is internal fu that you probably don't want to touch.</p> <h2>BUGS</h2>
<p>If your RDF asserts that Alice is Bob's AGENT and Bob is Alice's AGENT, then RDF::vCard::Export will eat your face. Don't do it.</p>
<p>Please report any other bugs to &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=RDF-vCard&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.w3.org/Submission/vcard-rdf/&gt;.</p>
<p>&lt;http://perlrdf.org/&gt;.</p>
<p>RDF::vCard::Babelfish.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
