---
title: "Dist::Inkt::Role::AddExternalRDF(3)"
name: "dist-inkt-role-addexternalrdf"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-inkt-role-addexternalrdf/"
description: "Dist::Inkt::Role::AddExternalRDF – Role to add data from sources outside the distribution"
---

<p>Dist::Inkt::Role::AddExternalRDF – Role to add data from sources outside the distribution</p> <h2>DESCRIPTION</h2>
<p>This role provides a way to add RDF data from outside the distribution. This would typically be used for statements that are common to various distributions.</p>
<p>Two files can be used: One containing statements that will be added to the DOAP of all distributions unconditionally, and one containing statements that will be added to the DOAP only if the subject of the statement matches a URI already in the data. The latter can be used to augment data conditionally.</p>
<p>The file location can be specified with two environment variables:</p>
<p>&quot;&lt;DIST_INKT_ADD_DATA&quot;&gt; for the first file, and &quot;&lt;DIST_INKT_FILTERED_DATA&quot; for the second file. If they are not given, the defaults are &quot;&lt;~/.dist-inkt-data.ttl&quot;&gt;, &quot;&lt;~/.dist-inkt-filtered-data.ttl&quot;&gt; respectively.</p>
<p>When these files are parsed, the parser will set the base URI to &quot;&lt;http://purl.org/NET/cpan-uri/dist/Distribution-Name/&quot;&gt;, where &quot;&lt;Distribution-Name&quot;&gt; is the name of your distribution. Thus, you can make statements about your project by simply using relative URLs, e.g.</p>

<pre> &lt;project&gt; doap:programming-language &quot;Perl&quot; .
</pre> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo, &quot;&lt;kjetilk@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2018 Kjetil Kjernsmo</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
