---
title: "Pithub::Repos::Starring(3)"
name: "pithub-repos-starring"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-starring/"
description: "Pithub::Repos::Starring – Github v3 Repo Starring API"
---

<p>Pithub::Repos::Starring – Github v3 Repo Starring API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>has_starred</h3>
<dl> 
<dt>•</dt> 
<dd>Check if you are starring a repository. <p>Requires for the user to be authenticated.</p>  <pre>    GET /user/starred/:user/:repo
    </pre> <p>Examples:</p>  <pre>    my $s = Pithub::Repos::Starring-&gt;new;
    my $result = $s-&gt;has_starred(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List all stargazers of a repository  <pre>    GET /repos/:user/:repo/stargazers
    </pre> <p>Examples:</p>  <pre>    my $s = Pithub::Repos::Starring-&gt;new;
    my $result = $s-&gt;list(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>list_repos</h3>
<ul> <li>List repositories being starred by a user.  <pre>    GET /users/:user/starred
    </pre> <p>Examples:</p>  <pre>    my $s = Pithub::Repos::Starring-&gt;new;
    my $result = $s-&gt;list_repos(
        user =&gt; 'plu',
    );
    </pre> </li> <li>List repos being starred by the authenticated user  <pre>    GET /user/starred
    </pre> <p>Examples:</p>  <pre>    my $s = Pithub::Repos::Starring-&gt;new;
    my $result = $s-&gt;list_repos;
    </pre> </li>
</ul> <h3>star</h3>
<dl> 
<dt>•</dt> 
<dd>Star a repository. <p>Requires for the user to be authenticated.</p>  <pre>    PUT /user/starred/:user/:repo
    </pre> <p>Examples:</p>  <pre>    my $s = Pithub::Repos::Starring-&gt;new;
    my $result = $s-&gt;star(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>unstar</h3>
<dl> 
<dt>•</dt> 
<dd>Unstar a repository. <p>Requires for the user to be authenticated.</p>  <pre>    DELETE /user/starred/:user/:repo
    </pre> <p>Examples:</p>  <pre>    my $s = Pithub::Repos::Starring-&gt;new;
    my $result = $s-&gt;unstar(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
