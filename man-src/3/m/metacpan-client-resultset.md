---
title: "MetaCPAN::Client::ResultSet(3)"
name: "metacpan-client-resultset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-resultset/"
description: "MetaCPAN::Client::ResultSet – A Result Set"
---

<p>MetaCPAN::Client::ResultSet – A Result Set</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>DESCRIPTION</h2>
<p>Object representing a result from Elastic Search. This is used for the complex (as in non-simple) queries to MetaCPAN. It provides easy access to the scroller and aggregations.</p> <h2>ATTRIBUTES</h2> <h3>scroller</h3>
<p>An MetaCPAN::Client::Scroll object.</p> <h3>items</h3>
<p>An arrayref of items to manually scroll over, instead of a scroller object.</p> <h3>index</h3>
<p>The entity of the result set. Available indices:</p>
<ul> <li>author</li> <li>distribution</li> <li>module</li> <li>release</li> <li>favorite</li> <li>file</li>
</ul> <h3>aggregations</h3>
<p>The aggregations available in the Elastic Search response.</p> <h2>METHODS</h2> <h3>next</h3>
<p>Iterator call to fetch the next result set object.</p> <h3>total</h3>
<p>Iterator call to fetch the total amount of objects available in result set.</p> <h3>has_scroller</h3>
<p>Predicate for ES scroller presence.</p> <h3>BUILDARGS</h3>
<p>Double checks construction of objects. You should never run this yourself.</p> <h3>BUILD</h3>
<p>Validates the object. You should never run this yourself.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
