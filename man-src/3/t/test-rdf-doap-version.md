---
title: "Test::RDF::DOAP::Version(3)"
name: "test-rdf-doap-version"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-rdf-doap-version/"
description: "Test::RDF::DOAP::Version – tests 'meta/changes.ttl' is up to date"
---

<p>Test::RDF::DOAP::Version – tests 'meta/changes.ttl' is up to date</p> <h2>DESCRIPTION</h2>
<dl> 
<dt>&quot;doap_version_ok($dist, $module)&quot;</dt> 
<dd>Reads all RDF in a distribution's &quot;meta&quot; directory and checks the distribution metadata matches the pattern:  <pre>        ?uri doap:release ?rel .
        ?rel doap:revision ?ver .
    </pre> <p>Where ?uri is the URI &quot;http://purl.org/NET/cpan-uri/dist/$dist/project&quot; and ?ver is &quot;$module-&gt;VERSION&quot;, as an xsd:string or plain literal.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Test-RDF-DOAP-Version&gt;.</p> <h2>SEE ALSO</h2>
<p>Module::Install::DOAPChangeSets.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2011-2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
