---
title: "RDF::TrineX::Parser::Pretdsl(3)"
name: "rdf-trinex-parser-pretdsl"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trinex-parser-pretdsl/"
description: "RDF::TrineX::Parser::Pretdsl – the Perl RDF Extended Turtle Domain-Specific Language"
---

<p>RDF::TrineX::Parser::Pretdsl – the Perl RDF Extended Turtle Domain-Specific Language</p> <h2>DESCRIPTION</h2>
<p>Pretdsl is a domain-specific language for describing Perl projects (in particular CPAN releases) in RDF triples. It can be seen as an enhanced version of Turtle/N3, or an application of ShorthandRDF.</p> <h3>About Pretdsl</h3>
<p>Pretdsl is Notation 3, plus...</p>
<p><i>Predefined prefixes</i></p>
<p>The following prefixes are pre-declared (though you can explicitly declare them, or redeclare them to be something else if you prefer...)</p>

<pre>        # RDFa 1.1 prefixes
        @prefix grddl:    &lt;http://www.w3.org/2003/g/data-view#&gt; .
        @prefix ma:       &lt;http://www.w3.org/ns/ma-ont#&gt; .
        @prefix owl:      &lt;http://www.w3.org/2002/07/owl#&gt; .
        @prefix rdf:      &lt;http://www.w3.org/1999/02/22-rdf-syntax-ns#&gt; .
        @prefix rdfa:     &lt;http://www.w3.org/ns/rdfa#&gt; .
        @prefix rdfs:     &lt;http://www.w3.org/2000/01/rdf-schema#&gt; .
        @prefix rif:      &lt;http://www.w3.org/2007/rif#&gt; .
        @prefix skos:     &lt;http://www.w3.org/2004/02/skos/core#&gt; .
        @prefix skosxl:   &lt;http://www.w3.org/2008/05/skos-xl#&gt; .
        @prefix wdr:      &lt;http://www.w3.org/2007/05/powder#&gt; .
        @prefix void:     &lt;http://rdfs.org/ns/void#&gt; .
        @prefix wdrs:     &lt;http://www.w3.org/2007/05/powder-s#&gt; .
        @prefix xhv:      &lt;http://www.w3.org/1999/xhtml/vocab#&gt; .
        @prefix xml:      &lt;http://www.w3.org/XML/1998/namespace&gt; .
        @prefix xsd:      &lt;http://www.w3.org/2001/XMLSchema#&gt; .
        @prefix cc:       &lt;http://creativecommons.org/ns#&gt; .
        @prefix ctag:     &lt;http://commontag.org/ns#&gt; .
        @prefix dc:       &lt;http://purl.org/dc/terms/&gt; .
        @prefix dcterms:  &lt;http://purl.org/dc/terms/&gt; .
        @prefix foaf:     &lt;http://xmlns.com/foaf/0.1/&gt; .
        @prefix gr:       &lt;http://purl.org/goodrelations/v1#&gt; .
        @prefix ical:     &lt;http://www.w3.org/2002/12/cal/icaltzd#&gt; .
        @prefix og:       &lt;http://ogp.me/ns#&gt; .
        @prefix rev:      &lt;http://purl.org/stuff/rev#&gt; .
        @prefix sioc:     &lt;http://rdfs.org/sioc/ns#&gt; .
        @prefix v:        &lt;http://rdf.data-vocabulary.org/#&gt; .
        @prefix vcard:    &lt;http://www.w3.org/2006/vcard/ns#&gt; .
        @prefix schema:   &lt;http://schema.org/&gt; .
        # Additional useful vocabularies
        @prefix cpant:       &lt;http://purl.org/NET/cpan-uri/terms#&gt;.
        @prefix dbug:        &lt;http://ontologi.es/doap-bugs#&gt; .
        @prefix dcs:         &lt;http://ontologi.es/doap-changeset#&gt; .
        @prefix deps:        &lt;http://ontologi.es/doap-deps#&gt; .
        @prefix doap:        &lt;http://usefulinc.com/ns/doap#&gt; .
        @prefix earl:        &lt;http://www.w3.org/ns/earl#&gt; .
        @prefix nfo:         &lt;http://www.semanticdesktop.org/ontologies/2007/03/22/nfo#&gt; .
        @prefix pretdsl:     &lt;http://ontologi.es/pretdsl#&gt; .
        @prefix pretdsl-dt:  &lt;http://ontologi.es/pretdsl#dt/&gt; .
</pre>
<p><i>Predefined terms</i></p>
<p>Like how Turtle defines &quot;a&quot; as a term that expands to rdf:type, Pretdsl defines some terms:</p>

<pre>        # Generally useful predicates
        @term label    rdfs:label .
        @term comment  rdfs:comment .
        @term seealso  rdfs:seeAlso .
        # Makefile predicates
        @term abstract_from          cpant:abstract_from .
        @term author_from            cpant:author_from .
        @term license_from           cpant:license_from .
        @term requires_from          cpant:requires_from .
        @term perl_version_from      cpant:perl_version_from .
        @term version_from           cpant:version_from .
        @term readme_from            cpant:readme_from .
        @term no_index               cpant:no_index .
        @term install_script         cpant:install_script .
        @term requires               cpant:requires .
        @term requires_external_bin  cpant:requires_external_bin .
        @term recommends             cpant:recommends .
        @term test_requires          cpant:test_requires .
        @term configure_requires     cpant:configure_requires .
        @term build_requires         cpant:build_requires .
        @term provides               cpant:provides .
        # Changelog predicates
        @term issued     dc:issued .
        @term changeset  dcs:changeset .
        @term item       dcs:item .
        @term versus     dcs:versus .
        # Changelog datatypes
        @term Addition            pretdsl-dt:Addition .
        @term BackCompat          pretdsl-dt:BackCompat .
        @term Bugfix              pretdsl-dt:Bugfix .
        @term Change              pretdsl-dt:Change .
        @term Documentation       pretdsl-dt:Documentation .
        @term Packaging           pretdsl-dt:Packaging .
        @term Regresion           pretdsl-dt:Regression .
        @term Removal             pretdsl-dt:Removal .
        @term SecurityFix         pretdsl-dt:SecurityFix .
        @term SecurityRegression  pretdsl-dt:SecurityRegression .
        @term Tests               pretdsl-dt:Tests .
        @term Update              pretdsl-dt:Update .
</pre>
<p><i>XSD datatype shorthands</i></p>
<p>Like how Turtle has shorthands for literals of type xsd:integer, xsd:double and xsd:boolean, such that they don't need quoting or an explicit datatype, Pretdsl defines shorthands for xsd:date and xsd:dateTime.</p>
<p>For xsd:date, just use YYYY-MM-DD format. For xsd:dateTime, use YYYY-MM-DDThh:mm:ss.sss+zzzz (seconds must be included, but fractions of seconds are optional; timezones are optional, and 'Z' is supported for UTC).</p>
<p><i>Perl-specific datatype shorthands</i></p>
<p>Pretdsl defines a special quoting style for Perl-specific resources. A quoted resource starts and ends with a backtick (`). The first backtick may also be preceded by a single letter which is used for disambiguation.</p>
<p>Distributions:</p>

<pre>        `HTML-HTML5-Parser`
        d`HTML-HTML5-Parser`
</pre>
<p>Releases:</p>

<pre>        `HTML-HTML5-Parser 0.200`
        `HTML-HTML5-Parser 0.200 cpan:TOBYINK`
        r`HTML-HTML5-Parser 0.200`
        r`HTML-HTML5-Parser 0.200 cpan:TOBYINK`
</pre>
<p>Files:</p>

<pre>        `./README`      # needs to contain a slash to disambiguate
        `xt/test.pod`   # with distributions
        f`README`       # or use explicit disambiguating letter
        
        # Files may be qualified with a release...
        f`README HTML-HTML5-Parser 0.200 cpan:TOBYINK`
</pre>
<p>Modules:</p>

<pre>        `HTML::HTML5::Parser`
        
        # The following are semantically identical
        m`HTML::HTML5::Parser`
        f`lib/HTML/HTML5/Parser.pm`
        
        # And so this is fine too...
        m`HTML::HTML5::Parser HTML-HTML5-Parser 0.200 cpan:TOBYINK`
        # Trailing &quot;::&quot; can disambiguate
        `JSON::`
</pre>
<p>Packages:</p>

<pre>        # Always need the disambiguation letter to avoid confusion
        # with modules
        p`HTML::HTML5::Parser`
</pre>
<p>The line between packages and modules is a little blurred. Future versions of Pretdsl may also provide datatype shorthands for classes and roles (in the Moose/Mouse sense).</p>
<p>CPAN IDs:</p>

<pre>        # It looks like a qname, but it's not. It's a case-insensitive
        # literal shorthand
        cpan:TOBYINK
        cpan:tobyink
</pre>
<p>RT Bugs:</p>

<pre>        # No the hash below doesn't start a comment.
        RT#12345
</pre>
<p><i>The Switch-a-Roo</i></p>
<p>All the Perl-specific datatypes, plus the changelog datatypes mentioned above are intercepted during the parse, and being added to the model as literals, they are replaced with blank nodes and URIs, and enriched with additional triples.</p>
<p>So the following Pretdsl which appears to have a literal subject:</p>

<pre> `Example-Distribution 0.001 cpan:TOBYINK`
     issued 2012-06-18 .
</pre>
<p>May be equivalent to the following Turtle:</p>

<pre> &lt;http://purl.org/NET/cpan-uri/dist/Example-Distribution/v_0-001&gt;
     a doap:Version ;
     dcterms:identifier &quot;Example-Distribution-0.001&quot;^^xsd:string ;
     doap:revision &quot;0.001&quot;^^xsd:string ;
     dcs:released-by cpan:tobyink ;
     doap:file-release &lt;http://backpan.cpan.org/authors/id/T/TO/TOBYINK/Example-Distribution-0.001.tar.gz&gt; ;
     dcterms:issued &quot;2012-06-18&quot;^^xsd:date .
 
 &lt;http://purl.org/NET/cpan-uri/dist/Example-Distribution/project&gt;
     doap:release &lt;http://purl.org/NET/cpan-uri/dist/Example-Distribution/v_0-001&gt; .
</pre> <h3>About the Parser</h3>
<p>The parser provides the same API as RDF::Trine::Parser::Notation3.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=RDF-TriN3&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine::Parser::NTriples, RDF::Trine::Parser::Turtle, RDF::Trine::Parser::Notation3, RDF::Trine::Parser::ShorthandRDF.</p>
<p>Module::Install::RDF, Module::Install::DOAP, Module::Install::DOAPChangeSets, Module::Package::RDF.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
