---
title: "MetaCPAN::Client::Scroll(3)"
name: "metacpan-client-scroll"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-scroll/"
description: "MetaCPAN::Client::Scroll – A MetaCPAN::Client scroller"
---

<p>MetaCPAN::Client::Scroll – A MetaCPAN::Client scroller</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>METHODS</h2> <h3>next</h3>
<p>get next matched document.</p> <h3>BUILDARGS</h3> <h3>DEMOLISH</h3> <h2>ATTRIBUTES</h2> <h3>aggregations</h3>
<p>The returned aggregations structure from agg requests.</p> <h3>base_url</h3>
<p>The base URL for sending server requests.</p> <h3>body</h3>
<p>The request body.</p> <h3>size</h3>
<p>The number of docs to pull from each shard per request.</p> <h3>time</h3>
<p>The lifetime of the scroller on the server.</p> <h3>total</h3>
<p>The total number of matches.</p> <h3>index</h3>
<p>The Elasticsearch index to query.</p> <h3>ua</h3>
<p>The user agent object for running requests.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
