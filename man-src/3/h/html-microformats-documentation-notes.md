---
title: "HTML::Microformats::Documentation::Notes(3)"
name: "html-microformats-documentation-notes"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-documentation-notes/"
description: "HTML::Microformats::Documentation::Notes – misc usage and design notes"
---

<p>HTML::Microformats::Documentation::Notes – misc usage and design notes</p> <h2>NOTES</h2> <h3>Byzantine Internals</h3>
<p>The internals of HTML::Microformats are pretty complicated - best to steer clear of them. Here are three usage patterns that mostly avoid dealing with the internals:</p>
<ul> <li><b>Parse a page and use it as a single RDF graph.</b> <p>A page can be parsed into an RDF::Trine::Model and queried using SPARQL.</p>  <pre>        use HTML::Microformats;
        use LWP::Simple qw[get];
        use RDF::Query;
        
        my $page  = 'http://example.net/';
        my $graph = HTML::Microformats
                       -&gt;new_document(get($page), $page)
                       -&gt;assume_all_profiles
                       -&gt;parse_microformats
                       -&gt;model;
        
        my $query = RDF::Query-&gt;new(&lt;&lt;SPARQL);
        PREFIX foaf: &lt;http://xmlns.com/foaf/0.1/&gt;
        SELECT DISTINCT ?friendname ?friendpage
        WHERE {
                &lt;$page&gt; ?p ?friendpage .
                ?person foaf:name ?friendname ;
                        foaf:page ?friendpage .
                FILTER (
                        isURI(?friendpage)
                        &amp;&amp; isLiteral(?friendname) 
                        &amp;&amp; regex(str(?p), &quot;^http://vocab.sindice.com/xfn#(.+)-hyperlink&quot;)
                )
        }
        SPARQL
        
        my $results = $query-&gt;execute($graph);
        while (my $result = $results-&gt;next)
        {
                printf(&quot;%s &lt;%s&gt;\n&quot;,
                        $result-&gt;{friendname}-&gt;literal_value,
                        $result-&gt;{friendpage}-&gt;uri,
                        );
        }
    </pre> </li> <li><b>Use the data method on each object.</b> <p>The &quot;data&quot; method on microformat objects returns a hashref of useful data.</p>  <pre>        use HTML::Microformats;
        use LWP::Simple qw[get];
        
        my $page     = 'http://example.net/';
        my @xfn_objs = HTML::Microformats
                       -&gt;new_document(get($page), $page)
                       -&gt;assume_all_profiles
                       -&gt;parse_microformats
                       -&gt;objects('XFN');
        
        while (my $xfn = shift @xfn_objs)
        {
                printf(&quot;%s &lt;%s&gt;\n&quot;,
                        $xfn-&gt;data-&gt;{title},
                        $xfn-&gt;data-&gt;{href},
                        );
        }
    </pre> <p>(If you're wondering why the second example's simpler it's because it returns somewhat dumber data.)</p> </li> <li><b>Convert to other formats.</b> <p>Various microformat objects have &quot;to_foo&quot; methods allowing the data to be exported in various formats..</p>  <pre>        use HTML::Microformats;
        use LWP::Simple qw[get];
        
        my $page     = 'http://example.net/';
        my @hcards   = HTML::Microformats
                       -&gt;new_document(get($page), $page)
                       -&gt;assume_all_profiles
                       -&gt;parse_microformats
                       -&gt;objects('hCard');
        
        print $_-&gt;to_vcard foreach @hcards;
    </pre> <p>Methods available are:</p> </li>
</ul> <ul> <li>&quot;to_vcard&quot; (hCard objects) <p>Exports as vCard 3.0.</p> </li> <li>&quot;to_vcard4&quot; (hCard objects) <p>Exports as vCard 4.0.</p> </li> <li>&quot;to_vcard4_xml&quot; (hCard objects) <p>Exports as vCard XML.</p> </li> <li>&quot;to_icalendar&quot; (hCalendar, hEvent, hTodo, hFreebusy, hAlarm and hEntry objects) <p>Exports as iCalendar.</p> </li> <li>&quot;to_atom&quot; (hAtom and hEntry objects) <p>Exports as Atom 1.0.</p> </li> <li>&quot;to_kml&quot; (geo objects) <p>Exports as KML 2.0.</p> </li> <li>&quot;serialialise_model(as =&gt; $format)&quot; (all microformat objects) <p>Exports as RDF, serialised as $format. (Format can be 'RDFXML', 'Turtle', 'NTriples', 'RDFJSON'.)</p> </li>
</ul>  <h3>Stuff that's b0rked</h3>
<p>The &quot;get_foo&quot;, &quot;set_foo&quot;, &quot;add_foo&quot;, &quot;clear_foo&quot; methods defined in HTML::Microformats::Format work unreliably and are poorly documented. You're better off using the &quot;data&quot; method and inspecting the returned structure for the data you need. This will be fixed in the future.</p> <h3>Here be monsters</h3>
<p>There are several parts of the code which are incredibly complicated and desperately need refactoring. This will be done at some point, so don't rely too much on their current behaviour.</p>
<p>&quot;stringify&quot; and &quot;_stringify_helper&quot; in HTML::Microformats::Utilities. The whole of HTML::Microformats::Mixin::Parser.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
