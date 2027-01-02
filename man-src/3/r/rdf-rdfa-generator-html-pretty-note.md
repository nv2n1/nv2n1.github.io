---
title: "RDF::RDFa::Generator::HTML::Pretty::Note(3)"
name: "rdf-rdfa-generator-html-pretty-note"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-rdfa-generator-html-pretty-note/"
description: "RDF::RDFa::Generator::HTML::Pretty::Note – a note about something"
---

<p>RDF::RDFa::Generator::HTML::Pretty::Note – a note about something</p> <h2>DESCRIPTION</h2>
<p>Often you'll want to create your own subclass of this as the basic notes are pretty limited (plain text only).</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;$note = RDF::RDFa::Generator::HTML::Pretty::Note-&gt;new($subject, $text)&quot;</dt> 
<dd>$subject is an RDF::Trine::Node (though probably not a Literal!) indicating the subject of the note. $text is the plain text content of the note.</dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$note-&gt;is_relevant_to($node)&quot;</dt> 
<dd>$node is an RDF::Trine::Node or Attean IRI or blank. Checks if the subject of $note is $node. <p>Alias: is_relevent_to.</p> </dd> 
<dt>&quot;$note-&gt;node($namespace, $tagname)&quot;</dt> 
<dd>Gets an XML::LibXML::Element representing the note. $namespace and $tagname are used to create the new element. If an unexpected namespace or tagname is supplied, may die. <p>Expected namespace is 'http://www.w3.org/1999/xhtml'. Expected tagname is any XHTML tag that can contain text nodes.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::RDFa::Generator, RDF::RDFa::Linter.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2010 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8 or, at your option, any later version of Perl 5 you may have available.</p>
