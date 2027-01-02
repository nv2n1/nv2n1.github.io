---
title: "HTML::Microformats::Format::hCard(3)"
name: "html-microformats-format-hcard"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hcard/"
description: "HTML::Microformats::Format::hCard – the hCard microformat"
---

<p>HTML::Microformats::Format::hCard – the hCard microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hCard;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @cards   = HTML::Microformats::Format::hCard-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $card (@cards)
 {
   print $card-&gt;get_fn . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hCard inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Method</h3>
<ul> <li>&quot;to_vcard&quot; <p>This method exports the hCard as a vCard 3.0. It requires RDF::vCard to work, and will throw an error at run-time if it's not available.</p> </li> <li>&quot;to_vcard4&quot; <p>This method exports the hCard as a vCard 3.0. It requires RDF::vCard to work, and will throw an error at run-time if it's not available.</p> </li> <li>&quot;to_vcard4_xml&quot; <p>This method exports the hCard as a vCard XML. It requires RDF::vCard and XML::LibXML to work, and will throw an error at run-time if it's not available.</p> </li>
</ul> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hCard supports hCard as described at &lt;http://microformats.org/wiki/hcard&gt;, with the following additions:</p>
<ul> <li>vCard 4.0 terms <p>This module includes additional property terms taken from the latest vCard 4.0 drafts. For example the property 'impp' may be used to mark up instant messaging addresses for a contact.</p> <p>The vCard 4.0 property 'kind' is used to record the kind of contact described by the hCard (an individual, an organisation, etc). In many cases this is automatically inferred.</p> </li> <li>Embedded species microformat <p>If the species microformat (see HTML::Microformats::Format::species) is found embedded within an hCard, then this is taken to be the species of a contact.</p> </li> <li>Embedded hMeasure <p>If the hMeasure microformat (see HTML::Microformats::Format::hMeasure) is found embedded within an hCard, and no 'item' property is provided, then the measurement is taken to pertain to the contact described by the hCard.</p> </li>
</ul> <h2>RDF OUTPUT</h2>
<p>Data is returned using the W3C's vCard vocabulary (&lt;http://www.w3.org/2006/vcard/ns#&gt;) with some supplemental terms from Toby Inkster's vCard extensions vocabulary (&lt;http://buzzword.org.uk/rdf/vcardx#&gt;) and occasional other terms.</p>
<p>After long deliberation on the &quot;has-a/is-a issue&quot;, the author of this module decided that the holder of a vCard and the vCard itself should be modelled as two separate resources, and this is how the data is returned. Some information about the holder of the vCard can be inferred from information about the vCard; for instance, the vCard's fn property can be used to determin the holder's foaf:name. This module uses FOAF (&lt;http://xmlns.com/foaf/0.1/&gt;) to represent information about the holder of the vCard.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
