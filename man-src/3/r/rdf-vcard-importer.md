---
title: "RDF::vCard::Importer(3)"
name: "rdf-vcard-importer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-vcard-importer/"
description: "RDF::vCard::Importer – import RDF data from vCard format"
---

<p>RDF::vCard::Importer – import RDF data from vCard format</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::vCard;
 use RDF::TrineShortcuts qw':all';
 
 my $importer = RDF::vCard::Importer-&gt;new;
 print $_
        foreach $importer-&gt;import_file('contacts.vcf');
 print rdf_string($importer-&gt;model =&gt; 'RDFXML');</code></pre><h2>DESCRIPTION</h2>
<p>This module reads vCards and writes RDF.</p> <h3>Constructor</h3>
<dl> 
<dt>•</dt> 
<dd>new(%options) <p>Returns a new RDF::vCard::Importer object and initialises it.</p> <p>The only valid option currently is <b>ua</b> which can be set to an LWP::UserAgent for those rare occasions that the Importer needs to fetch stuff from the Web.</p> </dd>
</dl> <h3>Methods</h3>
<ul> <li>&quot;init&quot; <p>Reinitialise the importer. Forgets any cards that have already been imported.</p> </li> <li>&quot;model&quot; <p>Return an RDF::Trine::Model containing data for all cards that have been imported since the importer was last initialised.</p> </li> <li>&quot;import_file($filename, %options)&quot; <p>Imports vCard data from a file on the file system.</p> <p>The data is added to the importer's model (and can be retrieved using the &quot;model&quot; method).</p> <p>This function returns a list of RDF::vCard::Entity objects, so it's also possible to access the data that way.</p> <p>There is currently only one supported option: &quot;lang&quot; which takes an ISO language code indicating the default language of text within the vCard data.</p> </li> <li>&quot;import_fh($filehandle, %options)&quot; <p>As per &quot;import_file&quot;, but operates on a file handle.</p> </li> <li>&quot;import_string($string, %options)&quot; <p>As per &quot;import_file&quot;, but operates on vCard data in a string.</p> </li> <li>import_url($url) <p>As per &quot;import_file&quot;, but fetches vCard data from a Web address.</p> <p>Sends an HTTP Accept header of:</p>  <pre>  text/directory;profile=vCard,
  text/vcard,
  text/x-vcard,
  text/directory;q=0.1
    </pre> </li>
</ul> <h3>vCard Input</h3>
<p>vCard 3.0 should be supported fairly completely. Some vCard 4.0 constructs will also work.</p>
<p>Much of the heavy lifting is performed by Text::vFile::asData, so this module may be affected by bugs in that distribution.</p> <h3>RDF Output</h3>
<p>Output uses the newer of the 2010 revision of the W3C's vCard vocabulary &lt;http://www.w3.org/Submission/vcard-rdf/&gt;. (Note that even though this was revised in 2010, the term URIs include &quot;2006&quot; in them.)</p>
<p>Some extensions from the namespace &lt;http://buzzword.org.uk/rdf/vcardx#&gt; are also output.</p>
<p>The AGENT property is currently omitted from output. This will be added in a later version.</p> <h2>SEE ALSO</h2>
<p>RDF::vCard.</p>
<p>&lt;http://www.w3.org/Submission/vcard-rdf/&gt;.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
