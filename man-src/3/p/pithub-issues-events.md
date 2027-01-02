---
title: "Pithub::Issues::Events(3)"
name: "pithub-issues-events"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-issues-events/"
description: "Pithub::Issues::Events – Github v3 Issue Events API"
---

<p>Pithub::Issues::Events – Github v3 Issue Events API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single event  <pre>    GET /repos/:user/:repo/issues/events/:id
    </pre> <p>Examples:</p>  <pre>    my $e = Pithub::Issues::Events-&gt;new;
    my $result = $e-&gt;get(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        event_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<ul> <li>List events for an issue  <pre>    GET /repos/:user/:repo/issues/:issue_id/events
    </pre> <p>Examples:</p>  <pre>    my $e = Pithub::Issues::Events-&gt;new;
    my $result = $e-&gt;list(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        issue_id =&gt; 1,
    );
    </pre> </li> <li>List events for a repository  <pre>    GET /repos/:user/:repo/issues/events
    </pre> <p>Examples:</p>  <pre>    my $e = Pithub::Issues::Events-&gt;new;
    my $result = $e-&gt;list(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
    );
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
