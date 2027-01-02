---
title: "MetaCPAN::Client::Cover(3)"
name: "metacpan-client-cover"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-cover/"
description: "MetaCPAN::Client::Cover – A Cover data object"
---

<p>MetaCPAN::Client::Cover – A Cover data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $cover = $mcpan-&gt;cover('Moose-2.2007');</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN cover entity object.</p> <h2>ATTRIBUTES</h2> <h3>distribution</h3>
<p>Returns the name of the distribution.</p> <h3>release</h3>
<p>Returns the name of the release.</p> <h3>version</h3>
<p>Returns the version of the release.</p> <h3>criteria</h3>
<p>Returns a hashref with the coverage stats for the release. Will contain one or more of the following keys: 'branch', 'condition', 'statement', 'subroutine', 'total'</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
