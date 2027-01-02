---
title: "Pithub::Repos::Stats(3)"
name: "pithub-repos-stats"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-stats/"
description: "Pithub::Repos::Stats – Github v3 repos / stats API"
---

<p>Pithub::Repos::Stats – Github v3 repos / stats API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>contributors</h3>
<p>Extra arguments</p>
<dl> 
<dt>•</dt> 
<dd>wait_for_200 <p>If this is set, and we receive the 202 status from github, we will sleep for this many seconds before trying the request again. We will keep trying until we get anything else than 202 status</p> </dd>
</dl>
<p>List contributors with stats</p>

<pre>    GET /repos/:user/:repo/stats/contributors
</pre>
<p>Examples:</p>

<pre>    my $repos  = Pithub::Repos::Stats-&gt;new;
    my $result = $repos-&gt;contributors( user =&gt; 'plu', repo =&gt; 'Pithub' );
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
