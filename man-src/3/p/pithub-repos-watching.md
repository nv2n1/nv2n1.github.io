---
title: "Pithub::Repos::Watching(3)"
name: "pithub-repos-watching"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-watching/"
description: "Pithub::Repos::Watching – Github v3 Repo Watching API"
---

<p>Pithub::Repos::Watching – Github v3 Repo Watching API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>is_watching</h3>
<dl> 
<dt>•</dt> 
<dd>Check if you are watching a repo  <pre>    GET /user/watched/:user/:repo
    </pre> <p>Examples:</p>  <pre>    my $w = Pithub::Repos::Watching-&gt;new;
    my $result = $w-&gt;is_watching(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>list_repos</h3>
<ul> <li>List repos being watched by a user  <pre>    GET /users/:user/watched
    </pre> <p>Examples:</p>  <pre>    my $w = Pithub::Repos::Watching-&gt;new;
    my $result = $w-&gt;list_repos( user =&gt; 'plu' );
    </pre> </li> <li>List repos being watched by the authenticated user  <pre>    GET /user/watched
    </pre> <p>Examples:</p>  <pre>    my $w = Pithub::Repos::Watching-&gt;new;
    my $result = $w-&gt;list_repos;
    </pre> </li>
</ul> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List watchers  <pre>    GET /repos/:user/:repo/watchers
    </pre> <p>Examples:</p>  <pre>    my $w = Pithub::Repos::Watching-&gt;new;
    my $result = $w-&gt;list(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h3>start_watching</h3>
<dl> 
<dt>•</dt> 
<dd>Watch a repo  <pre>    PUT /user/watched/:user/:repo
    </pre> <p>Examples:</p>  <pre>    my $w = Pithub::Repos::Watching-&gt;new;
    my $result = $w-&gt;start_watching(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h3>stop_watching</h3>
<dl> 
<dt>•</dt> 
<dd>Stop watching a repo  <pre>    DELETE /user/watched/:user/:repo
    </pre> <p>Examples:</p>  <pre>    my $w = Pithub::Repos::Watching-&gt;new;
    my $result = $w-&gt;stop_watching(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
