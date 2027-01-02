---
title: "RDF::DOAP(3)"
name: "rdf-doap"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-doap/"
description: "RDF::DOAP – an object-oriented interface for DOAP (Description of a Project) data"
---

<p>RDF::DOAP – an object-oriented interface for DOAP (Description of a Project) data</p> <h2>SYNOPSIS</h2>
<pre><code>   use feature 'say';
   use RDF::DOAP;
   
   my $url  = 'http://api.metacpan.org/source/DOY/Moose-2.0604/doap.rdf';
   my $doap = 'RDF::DOAP'-&gt;from_url($url);
   my $proj = $doap-&gt;project;
   
   say $proj-&gt;name;       # "Moose"
   
   say $_-&gt;name
      for @{ $proj-&gt;maintainer };</code></pre><h2>DESCRIPTION</h2>
<p>A little sparsely documented right now.</p>
<p>The RDF::DOAP class itself is mostly a wrapper for parsing RDF and building objects. Most of the interesting stuff is in the &quot;Bundled Classes&quot;.</p> <h3>Constructors</h3>
<dl> 
<dt>new(%attrs)</dt> 
<dd>You don't want to use this.</dd> 
<dt>from_url($url)</dt> 
<dd>Parse the RDF at the given URL and construct an RDF::DOAP object.</dd> 
<dt>&quot;from_file($fh, $base)&quot;</dt> 
<dd>Parse a file handle or file name. A base URL may be provided for resolving relative URI references; if omitted the base is assumed to be &quot;http://localhost/&quot; which is almost certainly wrong.</dd> 
<dt>from_model($model)</dt> 
<dd>Read DOAP from an existing RDF::Trine::Model.</dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>&quot;projects&quot;</dt> 
<dd>An arrayref; the list of software projects found in the input data. This cannot be provided in the constructor.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;project&quot;</dt> 
<dd>If &quot;projects&quot; contains only one project, returns it. <p>Otherwise, tries to guess which of the projects the input data was mostly trying to describe.</p> </dd>
</dl> <h3>Bundled Classes</h3>
<p>Within each of these classes, the attributes correspond roughly to the properties defined for them in the DOAP schema; however hyphens in property URIs become underscores in attribute names.</p>
<dl> 
<dt><b>RDF::DOAP::Resource</b></dt> 
<dd>Correponds roughly to the <i>rdfs:Resource</i> class, excluding literals.</dd> 
<dt><b>RDF::DOAP::Project</b></dt> 
<dd>Correponds to <i>doap:Project</i>.</dd> 
<dt><b>RDF::DOAP::Repository</b></dt> 
<dd>Correponds to <i>doap:Repository</i>.</dd> 
<dt><b>RDF::DOAP::Person</b></dt> 
<dd>Correponds to <i>foaf:Person</i>.</dd> 
<dt><b>RDF::DOAP::Version</b></dt> 
<dd>Correponds to <i>doap:Version</i>.</dd> 
<dt><b>RDF::DOAP::ChangeSet</b></dt> 
<dd>Correponds to <i>dcs:ChangeSet</i>.</dd> 
<dt><b>RDF::DOAP::Change</b></dt> 
<dd>Correponds to <i>dcs:Change</i>.</dd> 
<dt><b>RDF::DOAP::Issue</b></dt> 
<dd>Correponds to <i>dbug:Issue</i>.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/kjetilk/p5-rdf-doap/issues&gt;.</p> <h2>SEE ALSO</h2>
<ul> <li>Edd Dumbill's series of articles on DOAP's design: part 1 &lt;http://www.ibm.com/developerworks/xml/library/x-osproj/&gt;, part 2 &lt;http://www.ibm.com/developerworks/xml/library/x-osproj2/&gt;, part 3 &lt;http://www.ibm.com/developerworks/xml/library/x-osproj4/&gt; and part 4 &lt;http://www.ibm.com/developerworks/xml/library/x-osproj3/&gt;</li> <li>The DOAP Schema &lt;http://usefulinc.com/ns/doap#&gt;.</li> <li>The DOAP Change Sets Schema &lt;http://ontologi.es/doap-changeset#&gt;.</li> <li>The DOAP Bugs Schema &lt;http://ontologi.es/doap-bugs#&gt;.</li>
</ul> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;. Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013 by Toby Inkster, 2017 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
