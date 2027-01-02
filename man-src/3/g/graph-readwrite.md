---
title: "Graph::ReadWrite(3)"
name: "graph-readwrite"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-readwrite/"
description: "Graph::ReadWrite – modules for reading and writing directed graphs"
---

<p>Graph::ReadWrite – modules for reading and writing directed graphs</p> <h2>DESCRIPTION</h2>
<p>This module is a placeholder in the Graph-ReadWrite distribution, which is a collection of modules for reading and writing directed graphs.</p>
<p>You don't use &quot;Graph::ReadWrite&quot;, you use one of the reader or writer modules for a specific format:</p>
<ul> <li>Graph::Reader::Dot - class for reading a Graph instance from Dot format.</li> <li>Graph::Reader::HTK - read an HTK lattice in as an instance of Graph.</li> <li>Graph::Reader::XML - class for reading a Graph instance from XML</li> <li>Graph::Writer::Dot - write out directed graph in Dot format</li> <li>Graph::Writer::HTK - write a perl Graph out as an HTK lattice file</li> <li>Graph::Writer::VCG - write out directed graph in VCG format</li> <li>Graph::Writer::XML - write out directed graph as XML</li> <li>Graph::Writer::daVinci - write out directed graph in daVinci format</li>
</ul> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilb/Graph-ReadWrite&gt;</p> <h2>AUTHOR</h2>
<p>Neil Bowers &lt;neilb@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2001-2015 by Neil Bowers &lt;neilb@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
