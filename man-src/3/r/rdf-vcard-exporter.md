---
title: "RDF::vCard::Exporter(3)"
name: "rdf-vcard-exporter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-vcard-exporter/"
description: "RDF::vCard::Exporter – export RDF data to vCard format"
---

<p>RDF::vCard::Exporter – export RDF data to vCard format</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::vCard;
 
 my $input    = "http://example.com/contact-data.rdf";
 my $exporter = RDF::vCard::Exporter-&gt;new(vcard_version =&gt; 3);
 
 print $_ foreach $exporter-&gt;export_cards($input);</code></pre><h2>DESCRIPTION</h2>
<p>This module reads RDF and writes vCards.</p> <h3>Constructor</h3>
<dl> 
<dt>•</dt> 
<dd>new(%options) <p>Returns a new RDF::vCard::Exporter object.</p> <p>Options:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>vcard_version</b> - '3' or '4'. This module will happily use vCard 3.0 constructs in vCard 4.0 and vice versa. But in certain places it can lean one way or the other. This option allows you to influence that.</dd>
</dl>  <h3>Methods</h3>
<ul> <li>&quot;export_cards($input, %options)&quot; <p>Returns a list of vCards found in the input, in no particular order.</p> <p>The input may be a URI, file name, RDF::Trine::Model or anything else that can be handled by the &quot;rdf_parse&quot; method of RDF::TrineShortcuts.</p> <p>Supported options include <b>sort</b> which, if set to true, causes the output to be sorted by name (as well as is possible); <b>source</b> which allows you to provide the URL where the cards were sourced from; and <b>prodid</b> which allows you to set the product ID used in the output.</p> <p>(A prodid must be in FPI format to be valid, though the module doesn't check this. undef is allowed. By default, RDF::vCard:Exporter uses its own prodid, and unless you have a good reason to change this, you should probably let it.)</p> <p>e.g.</p>  <pre>  my @cards = $exporter-&gt;export_cards(
    $some_data,
    sort   =&gt; 1,
    source =&gt; 'http://bigcorp.example.com/data.rdf',
    prodid =&gt; '+//IDN example.net//NONSGML MyScript v 0.1//EN',
    );
    </pre> <p>Each item in the list returned is an RDF::vCard::Entity, though that class overloads stringification, so you can just treat each item as a string mostly.</p> </li> <li>&quot;export_card($input, $subject, %options)&quot; <p>As per &quot;export_cards&quot; but exports just a single card.</p> <p>The subject provided must be an RDF::Trine::Node::Blank or RDF::Trine::Node::Resource of type v:VCard.</p> </li> <li>&quot;is_v3&quot; <p>Returns true if this exporter is in vCard 3.0 mode.</p> </li> <li>&quot;is_v4&quot; <p>Returns true if this exporter is in vCard 4.0 mode.</p> </li>
</ul> <h3>RDF Input</h3>
<p>Input is expected to use the newer of the 2010 revision of the W3C's vCard vocabulary &lt;http://www.w3.org/Submission/vcard-rdf/&gt;. (Note that even though this was revised in 2010, the term URIs include &quot;2006&quot; in them.)</p>
<p>Some extensions from the namespace &lt;http://buzzword.org.uk/rdf/vcardx#&gt; are also supported. (Namely: vx:usage, vx:kind, vx:gender, vx:sex, vx:dday, vx:anniversary, vx:lang, vx:caladruri, vx:caluri, vx:fburl, vx:impp, vx:source.)</p>
<p>The module author has made the decision not to support FOAF and other RDF vocabularies that may be used to model contact information for people and organisations, as they do not necessarily map cleanly onto vCard. People hoping to map non-vCard RDF to vCard using this module may have some luck pre-processing their RDF using a rules-based reasoner.</p> <h3>vCard Output</h3>
<p>The output of this module mostly aims at vCard 3.0 (RFC 2426) compliance. In the face of weird input data though, (e.g. an FN property that is a URI instead of a literal) it can pretty easily descend into exporting junk, non-compliant vCards.</p>
<p>Many vCard 4.0 properties, such as the IMPP and KIND, are also supported.</p>
<p>The <b>vcard_version</b> constructor option allows you to influence how some properties like GEO and TEL (which differ between 3.0 and 4.0) are output.</p> <h2>SEE ALSO</h2>
<p>RDF::vCard, HTML::Microformats, RDF::TrineShortcuts.</p>
<p>&lt;http://www.w3.org/Submission/vcard-rdf/&gt;.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
