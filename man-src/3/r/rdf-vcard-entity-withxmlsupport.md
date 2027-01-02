---
title: "RDF::vCard::Entity::WithXmlSupport(3)"
name: "rdf-vcard-entity-withxmlsupport"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-vcard-entity-withxmlsupport/"
description: "RDF::vCard::Entity::WithXmlSupport – subclass of RDF::vCard::Entity"
---

<p>RDF::vCard::Entity::WithXmlSupport – subclass of RDF::vCard::Entity</p> <h2>DESCRIPTION</h2>
<p>Subclass of RDF::vCard::Entity with XML output support.</p>
<p>Requires XML::LibXML.</p> <h3>Constructor</h3>
<ul> <li>new(%options) <p>As per RDF::vCard::Entity.</p> </li> <li>promote($entity) <p>Clones an existing RDF::vCard::Entity, but adds XML support.</p> </li>
</ul> <h3>Methods</h3>
<p>As per RDF::vCard::Entity, but also:</p>
<ul> <li>to_xml() <p>Formats the object according to the vCard XML Internet Draft.</p> </li> <li>add_to_document($document) <p>Given an XML::LibXML::Document object, adds the vCard data to the document as a child of the root element.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>RDF::vCard.</p>
<p>&lt;http://tools.ietf.org/id/draft-ietf-vcarddav-vcardxml-06.txt&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
