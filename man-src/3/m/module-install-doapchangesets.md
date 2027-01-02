---
title: "Module::Install::DOAPChangeSets(3)"
name: "module-install-doapchangesets"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-doapchangesets/"
description: "Module::Install::DOAPChangeSets – write your distribution change log in RDF"
---

<p>Module::Install::DOAPChangeSets – write your distribution change log in RDF</p> <h2>DESCRIPTION</h2>
<p>This package allows you to write your Changes file in Turtle or RDF/XML and autogenerate a human-readable text file.</p>
<p>To do this, create an RDF file called &quot;meta/changes.ttl&quot; (or something like that) and describe your distribution's changes in RDF using the Dublin Core, DOAP, and DOAP Change Sets vocabularies. Then in your Makefile.PL, include:</p>

<pre>  write_doap_changes &quot;meta/changes.ttl&quot;, &quot;Changes&quot;, &quot;turtle&quot;;
</pre>
<p>This line will read your data from the file named as the first argument, parse it using either Turtle or RDFXML parsers (the third argument), and output a human-readable changelog to the file named as the second argument.</p>
<p>The defaults are &quot;meta/changes.ttl&quot;, &quot;Changes&quot;, &quot;turtle&quot;, so if you name the files like that, then you can exclude all the arguments and just include this in your Makefile.PL:</p>

<pre>  write_doap_changes;
</pre>
<p>There's also a line you can use to output a Changes.xml file:</p>

<pre>  write_doap_changes_xml &quot;meta/changes.ttl&quot;, &quot;Changes.xml&quot;, &quot;turtle&quot;;
</pre> <h3>Integration with Module::Install::RDF</h3>
<p>Module::Install::RDF reads all the RDF it can find in 'meta'. If you invoke Module::Install::RDF before invoking Module::Install::DOAPChangeSets, then this module will use Module::Install::RDF's copy of the data.</p> <h2>WHY?</h2>
<p>Why not?</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>Module::Install, Module::Install::DOAPChangeSets::Format , Module::Install::RDF.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010-2011 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
