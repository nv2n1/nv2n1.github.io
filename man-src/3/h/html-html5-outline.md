---
title: "HTML::HTML5::Outline(3)"
name: "html-html5-outline"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-html5-outline/"
description: "HTML::HTML5::Outline – implementation of the HTML5 Outline algorithm"
---

<p>HTML::HTML5::Outline – implementation of the HTML5 Outline algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>        use JSON;
        use HTML::HTML5::Outline;
        
        my $html = &lt;&lt;'HTML';
        &lt;!doctype html&gt;
        &lt;h1&gt;Hello&lt;/h1&gt;
        &lt;h2&gt;World&lt;/h2&gt;
        &lt;h1&gt;Good Morning&lt;/h1&gt;
        &lt;h2&gt;Vietnam&lt;/h2&gt;
        HTML
        
        my $outline = HTML::HTML5::Outline-&gt;new($html);
        print to_json($outline-&gt;to_hashref, {pretty=&gt;1,canonical=&gt;1});</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of the HTML5 Outline algorithm, as per &lt;http://www.w3.org/TR/html5/sections.html#outlines&gt;.</p>
<p>The module can output a JSON-friendly hashref, or an RDF model.</p> <h3>Constructor</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;HTML::HTML5::Outline-&gt;new($html, %options)&quot; <p>Construct a new outline. $html is the HTML to generate an outline from, either as an HTML or XHTML string, or as an XML::LibXML::Document object.</p> <p>Options:</p> </dd>
</dl> <ul> <li><b>default_language</b> - default language to assume text is in when no lang/xml:lang attribute is available. e.g. 'en-gb'.</li> <li><b>element_subjects</b> - rather advanced feature that doesn't bear explaining. See USE WITH RDF::RDFA::PARSER for an example.</li> <li><b>microformats</b> - support &quot;&lt;ul class=&quot;xoxo&quot;&gt;&quot;, &quot;&lt;ol class=&quot;xoxo&quot;&gt;&quot; and &quot;&lt;whatever class=&quot;figure&quot;&gt;&quot; as sectioning elements (like &quot;&lt;section&gt;&quot;, &quot;&lt;figure&gt;&quot;, etc). Boolean, defaults to false.</li> <li><b>parser</b> - 'html' (default) or 'xml' - choose the parser to use for XHTML/HTML. If the constructor is passed an XML::LibXML::Document, this is ignored.</li> <li><b>suppress_collections</b> - allows rdf:List stuff to be suppressed from RDF output. RDF output - especially in Turtle format - looks somewhat nicer without them, but if you care about the order of headings and sections, then you'll want them. Boolean, defaults to false.</li> <li><b>uri</b> - the document URI for resolving relative URI references. Only really used by the RDF output.</li>
</ul>  <h3>Object Methods</h3>
<ul> <li>&quot;to_hashref&quot; <p>Returns data as a nested hashref/arrayref structure. Dump it as JSON and you'll figure out the format pretty easily.</p> </li> <li>&quot;to_rdf&quot; <p>Returns data as a n RDF::Trine::Model. Requires RDF::Trine to be installed. Otherwise this method won't exist.</p> </li> <li>&quot;primary_outlinee&quot; <p>Returns a HTML::HTML5::Outline::Outlinee element representing the outline for the page.</p> </li>
</ul> <h3>Class Methods</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;has_rdf&quot; <p>Indicates whether the &quot;to_rdf&quot; object method exists.</p> </dd>
</dl> <h2>USE WITH RDF::RDFA::PARSER</h2>
<p>This module produces RDF data where many of the resources described are HTML elements. RDFa data typically does not, but RDF::RDFa::Parser does also support some extensions to RDFa which do (e.g. support for the &quot;cite&quot; and &quot;role&quot; attributes). It's useful to combine the RDF data from each, and RDF::RDFa::Parser 1.093 and upwards contains a few shims to make this possible.</p>
<p>Without further ado...</p>

<pre>        use HTML::HTML5::Outline;
        use RDF::RDFa::Parser 1.093;
        use RDF::TrineShortcuts;
        my $rdfa = RDF::RDFa::Parser-&gt;new(
                $html_source,
                $base_url,
                RDF::RDFa::Parser::Config-&gt;new(
                        'html5', '1.1',
                        role_attr     =&gt; 1,
                        cite_attr     =&gt; 1,
                        longdesc_attr =&gt; 1,
                        ),
                )-&gt;consume;
        
        my $outline = HTML::HTML5::Outline-&gt;new(
                $rdfa-&gt;dom,
                uri              =&gt; $rdfa-&gt;uri,
                element_subjects =&gt; $rdfa-&gt;element_subjects,
                );
        
        # Merging two graphs is pretty complicated in RDF::Trine
        # but a little easier with RDF::TrineShortcuts...
        my $combined = rdf_parse();
        rdf_parse($rdfa-&gt;graph,     model =&gt; $combined);
        rdf_parse($outline-&gt;to_rdf, model =&gt; $combined);
        
        my $NS = {
                dc    =&gt; 'http://purl.org/dc/terms/',
                o     =&gt; 'http://ontologi.es/outline#',
                type  =&gt; 'http://purl.org/dc/dcmitype/',
                xs    =&gt; 'http://www.w3.org/2001/XMLSchema#',
                xhv   =&gt; 'http://www.w3.org/1999/xhtml/vocab#',
                };
        
        print rdf_string($combined =&gt; 'Turtle', namespaces =&gt; $NS);
</pre> <h2>SEE ALSO</h2>
<p>HTML::HTML5::Outline::RDF, HTML::HTML5::Outline::Outlinee, HTML::HTML5::Outline::Section.</p>
<p>HTML::HTML5::Parser, HTML::HTML5::Sanity.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module is a fork of the document structure parser from Swignition &lt;http://buzzword.org.uk/swignition/&gt;.</p>
<p>That in turn includes the following credits: thanks to Ryan King and Geoffrey Sneddon for pointing me towards [the HTML5] algorithm. I also used Geoffrey's python implementation as a crib sheet to help me figure out what was supposed to happen when the HTML5 spec was ambiguous.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2008-2011 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
