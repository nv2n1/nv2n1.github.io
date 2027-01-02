---
title: "Pithub::Repos::Forks(3)"
name: "pithub-repos-forks"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-forks/"
description: "Pithub::Repos::Forks – Github v3 Repo Forks API"
---

<p>Pithub::Repos::Forks – Github v3 Repo Forks API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a fork for the authenticated user.  <pre>    POST /repos/:user/:repo/forks
    </pre> <p>Examples:</p>  <pre>    my $f = Pithub::Repos::Forks-&gt;new;
    my $result = $f-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    # or fork to an org
    my $result = $f-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        org  =&gt; 'CPAN-API',
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List forks  <pre>    GET /repos/:user/:repo/forks
    </pre> <p>Examples:</p>  <pre>    my $f = Pithub::Repos::Forks-&gt;new;
    my $result = $f-&gt;list(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
