---
title: "RDF::DOAP::ChangeSets(3)"
name: "rdf-doap-changesets"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-doap-changesets/"
description: "RDF::DOAP::ChangeSets – create pretty ChangeLogs from RDF"
---

<p>RDF::DOAP::ChangeSets – create pretty ChangeLogs from RDF</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::DOAP::ChangeSets;
 use URI::file;
 
 my $file     = 'path/to/changelog.rdf';
 my $file_uri = URI::file-&gt;new_abs($file);
 
 my $dcs = RDF::DOAP::ChangeSets-&gt;new(
             $file_uri, undef, undef, 'RDFXML');
 print $dcs-&gt;to_string;</code></pre><h2>DESCRIPTION</h2>
<p>This module takes software changelogs written in the RDF DOAP Change Sets vocabulary and produces human-readable changelogs.</p>
<dl> 
<dt>&quot;RDF::DOAP::ChangeSets-&gt;new($uri, $data, $type, $fmt)&quot;</dt> 
<dd>Creates and initialises an object. <p>$uri is a URL for the input data. The URL is used to query the RDF data for the heading of the output changelog. It may be passed as either a string, or a URI object.</p> <p>$data is the RDF data to use as input. It may be passed as a string, or as an RDF::Trine::Model object. If undefined, this module will attempt to read data from the URL using LWP::Simple.</p> <p>$type gives the constructor a hint as to the RDF vocabulary you are using. For DOAP Change Sets, use 'current'; for Aaron Cope's Changefile vocab, use 'legacy'; to autodetect, use 'auto'. By default, performs autodetection. This module may crash and burn if you try to mix both vocabs!!</p> <p>$fmt provides a hint as to what RDF format you're using. By default, Turtle is assumed. Valid values are whatever RDF::Trine::Parser-&gt;new accepts.</p> </dd> 
<dt>&quot;$changeset-&gt;is_legacy&quot;</dt> 
<dd>Boolean, indicating if a legacy vocab is being used.</dd> 
<dt>&quot;$changeset-&gt;is_current&quot;</dt> 
<dd>Boolean, indicating if the current vocab is being used.</dd> 
<dt>&quot;$changeset-&gt;model&quot;</dt> 
<dd>RDF::Trine::Model object representing the changelog data.</dd> 
<dt>&quot;$changeset-&gt;uri&quot;</dt> 
<dd>String representing the changelog URI.</dd> 
<dt>&quot;$changeset-&gt;to_string&quot;</dt> 
<dd>Creates a human-readable representation of the changelog.</dd> 
<dt>&quot;$changeset-&gt;to_file($filename)&quot;</dt> 
<dd>Same as &quot;to_string&quot;, but outputs to a file.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine, CPAN::Changes::Spec, Module::Install::DOAPChangeSets.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
