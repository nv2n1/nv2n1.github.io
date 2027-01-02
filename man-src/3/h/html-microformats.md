---
title: "HTML::Microformats(3)"
name: "html-microformats"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats/"
description: "HTML::Microformats – parse microformats in HTML"
---

<p>HTML::Microformats – parse microformats in HTML</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats;
 
 my $doc = HTML::Microformats
             -&gt;new_document($html, $uri)
             -&gt;assume_profile(qw(hCard hCalendar));
 print $doc-&gt;json(pretty =&gt; 1);
 
 use RDF::TrineShortcuts qw(rdf_query);
 my $results = rdf_query($sparql, $doc-&gt;model);</code></pre><h2>DESCRIPTION</h2>
<p>The HTML::Microformats module is a wrapper for parser and handler modules of various individual microformats (each of those modules has a name like HTML::Microformats::Format::Foo).</p>
<p>The general pattern of usage is to create an HTML::Microformats object (which corresponds to an HTML document) using the &quot;new_document&quot; method; then ask for the data, as a Perl hashref, a JSON string, or an RDF::Trine model.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;$doc = HTML::Microformats-&gt;new_document($html, $uri, %opts)&quot;</dt> 
<dd>Constructs a document object. <p>$html is the HTML or XHTML source (string) or an XML::LibXML::Document.</p> <p>$uri is the document URI, important for resolving relative URL references.</p> <p>%opts are additional parameters; currently only one option is defined: $opts{'type'} is set to 'text/html' or 'application/xhtml+xml', to control how $html is parsed.</p> </dd>
</dl> <h3>Profile Management</h3>
<p>HTML::Microformats uses HTML profiles (i.e. the profile attribute on the HTML &lt;head&gt; element) to detect which Microformats are used on a page. Any microformats which do not have a profile URI declared will not be parsed.</p>
<p>Because many pages fail to properly declare which profiles they use, there are various profile management methods to tell HTML::Microformats to assume the presence of particular profile URIs, even if they're actually missing.</p>
<dl> 
<dt>&quot;$doc-&gt;profiles&quot;</dt> 
<dd>This method returns a list of profile URIs declared by the document.</dd> 
<dt>&quot;$doc-&gt;has_profile(@profiles)&quot;</dt> 
<dd>This method returns true if and only if one or more of the profile URIs in @profiles is declared by the document.</dd> 
<dt>&quot;$doc-&gt;add_profile(@profiles)&quot;</dt> 
<dd>Using &quot;add_profile&quot; you can add one or more profile URIs, and they are treated as if they were found in the document. <p>For example:</p>  <pre> $doc-&gt;add_profile('http://microformats.org/profile/rel-tag')
    </pre> <p>This is useful for adding profile URIs declared outside the document itself (e.g. in HTTP headers).</p> <p>Returns a reference to the document.</p> </dd> 
<dt>&quot;$doc-&gt;assume_profile(@microformats)&quot;</dt> 
<dd>For example:  <pre> $doc-&gt;assume_profile(qw(hCard adr geo))
    </pre> <p>This method acts similarly to &quot;add_profile&quot; but allows you to use names of microformats rather than URIs.</p> <p>Microformat names are case sensitive, and must match HTML::Microformats::Format::Foo module names.</p> <p>Returns	a reference to the document.</p> </dd> 
<dt>&quot;$doc-&gt;assume_all_profiles&quot;</dt> 
<dd>This method is equivalent to calling &quot;assume_profile&quot; for all known microformats. <p>Returns	a reference to the document.</p> </dd>
</dl> <h3>Parsing Microformats</h3>
<p>Generally speaking, you can skip this. The &quot;data&quot;, &quot;json&quot; and &quot;model&quot; methods will automatically do this for you.</p>
<dl> 
<dt>&quot;$doc-&gt;parse_microformats&quot;</dt> 
<dd>Scans through the document, finding microformat objects. <p>On subsequent calls, does nothing (as everything is already parsed).</p> <p>Returns	a reference to the document.</p> </dd> 
<dt>&quot;$doc-&gt;clear_microformats&quot;</dt> 
<dd>Forgets information gleaned by &quot;parse_microformats&quot; and thus allows &quot;parse_microformats&quot; to be run again. This is useful if you've modified or added some profiles between runs of &quot;parse_microformats&quot;. <p>Returns	a reference to the document.</p> </dd>
</dl> <h3>Retrieving Data</h3>
<p>These methods allow you to retrieve the document's data, and do things with it.</p>
<dl> 
<dt>&quot;$doc-&gt;objects($format);&quot;</dt> 
<dd>$format is, for example, 'hCard', 'adr' or 'RelTag'. <p>Returns a list of objects of that type. (If called in scalar context, returns an arrayref.)</p> <p>Each object is, for example, an HTML::Microformat::hCard object, or an HTML::Microformat::RelTag object, etc. See the relevant documentation for details.</p> </dd> 
<dt>&quot;$doc-&gt;all_objects&quot;</dt> 
<dd>Returns a hashref of data. Each hashref key is the name of a microformat (e.g. 'hCard', 'RelTag', etc), and the values are arrayrefs of objects. <p>Each object is, for example, an HTML::Microformat::hCard object, or an HTML::Microformat::RelTag object, etc. See the relevant documentation for details.</p> </dd> 
<dt>&quot;$doc-&gt;json(%opts)&quot;</dt> 
<dd>Returns data roughly equivalent to the &quot;all_objects&quot; method, but as a JSON string. <p>%opts is a hash of options, suitable for passing to the JSON module's to_json function. The 'convert_blessed' and 'utf8' options are enabled by default, but can be disabled by explicitly setting them to 0, e.g.</p>  <pre>  print $doc-&gt;json( pretty=&gt;1, canonical=&gt;1, utf8=&gt;0 );
    </pre> </dd> 
<dt>&quot;$doc-&gt;model&quot;</dt> 
<dd>Returns data as an RDF::Trine::Model, suitable for serialising as RDF or running SPARQL queries.</dd> 
<dt>&quot;$object-&gt;serialise_model(as =&gt; $format)&quot;</dt> 
<dd>As &quot;model&quot; but returns a string.</dd> 
<dt>&quot;$doc-&gt;add_to_model($model)&quot;</dt> 
<dd>Adds data to an existing RDF::Trine::Model. <p>Returns a reference to the document.</p> </dd>
</dl> <h3>Utility Functions</h3>
<dl> 
<dt>&quot;HTML::Microformats-&gt;modules&quot;</dt> 
<dd>Returns a list of Perl modules, each of which implements a specific microformat.</dd> 
<dt>&quot;HTML::Microformats-&gt;formats&quot;</dt> 
<dd>As per &quot;modules&quot;, but strips 'HTML::Microformats::Format::' off the module name, and sorts alphabetically.</dd>
</dl> <h2>WHY ANOTHER MICROFORMATS MODULE?</h2>
<p>There already exist two microformats packages on CPAN (see Text::Microformat and Data::Microformat), so why create another?</p>
<p>Firstly, HTML::Microformats isn't being created from scratch. It's actually a fork/clean-up of a non-CPAN application (Swignition), and in that sense predates Text::Microformat (though not Data::Microformat).</p>
<p>It has a number of other features that distinguish it from the existing packages:</p>
<ul> <li>It supports more formats. <p>HTML::Microformats supports hCard, hCalendar, rel-tag, geo, adr, rel-enclosure, rel-license, hReview, hResume, hRecipe, xFolk, XFN, hAtom, hNews and more.</p> </li> <li>It supports more patterns. <p>HTML::Microformats supports the include pattern, abbr pattern, table cell header pattern, value excerpting and other intricacies of microformat parsing better than the other modules on CPAN.</p> </li> <li>It offers RDF support. <p>One of the key features of HTML::Microformats is that it makes data available as RDF::Trine models. This allows your application to benefit from a rich, feature-laden Semantic Web toolkit. Data gleaned from microformats can be stored in a triple store; output in RDF/XML or Turtle; queried using the SPARQL or RDQL query languages; and more.</p> <p>If you're not comfortable using RDF, HTML::Microformats also makes all its data available as native Perl objects.</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Documentation::Notes.</p>
<p>Individual format modules:</p>
<ul> <li>HTML::Microformats::Format::adr</li> <li>HTML::Microformats::Format::figure</li> <li>HTML::Microformats::Format::geo</li> <li>HTML::Microformats::Format::hAtom</li> <li>HTML::Microformats::Format::hAudio</li> <li>HTML::Microformats::Format::hCalendar</li> <li>HTML::Microformats::Format::hCard</li> <li>HTML::Microformats::Format::hListing</li> <li>HTML::Microformats::Format::hMeasure</li> <li>HTML::Microformats::Format::hNews</li> <li>HTML::Microformats::Format::hProduct</li> <li>HTML::Microformats::Format::hRecipe</li> <li>HTML::Microformats::Format::hResume</li> <li>HTML::Microformats::Format::hReview</li> <li>HTML::Microformats::Format::hReviewAggregate</li> <li>HTML::Microformats::Format::OpenURL_COinS</li> <li>HTML::Microformats::Format::RelEnclosure</li> <li>HTML::Microformats::Format::RelLicense</li> <li>HTML::Microformats::Format::RelTag</li> <li>HTML::Microformats::Format::species</li> <li>HTML::Microformats::Format::VoteLinks</li> <li>HTML::Microformats::Format::XFN</li> <li>HTML::Microformats::Format::XMDP</li> <li>HTML::Microformats::Format::XOXO</li>
</ul>
<p>Similar modules: RDF::RDFa::Parser, HTML::HTML5::Microdata::Parser, XML::Atom::Microformats, Text::Microformat, Data::Microformats.</p>
<p>Related web sites: &lt;http://microformats.org/&gt;, &lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
