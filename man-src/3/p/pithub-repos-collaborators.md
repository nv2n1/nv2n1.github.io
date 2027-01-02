---
title: "Pithub::Repos::Collaborators(3)"
name: "pithub-repos-collaborators"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-collaborators/"
description: "Pithub::Repos::Collaborators – Github v3 Repo Collaborators API"
---

<p>Pithub::Repos::Collaborators – Github v3 Repo Collaborators API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>add</h3>
<dl> 
<dt>•</dt> 
<dd>Add collaborator  <pre>    PUT /repos/:user/:repo/collaborators/:user
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Collaborators-&gt;new;
    my $result = $c-&gt;add(
        user         =&gt; 'plu',
        repo         =&gt; 'Pithub',
        collaborator =&gt; 'rbo',
    );
    </pre> </dd>
</dl> <h3>is_collaborator</h3>
<dl> 
<dt>•</dt> 
<dd>Get  <pre>    GET /repos/:user/:repo/collaborators/:user
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Collaborators-&gt;new;
    my $result = $c-&gt;is_collaborator(
        user         =&gt; 'plu',
        repo         =&gt; 'Pithub',
        collaborator =&gt; 'rbo',
    );
    if ( $result-&gt;is_success ) {
        print &quot;rbo is added as collaborator to Pithub\n&quot;;
    }
    elsif ( $result-&gt;code == 404 ) {
        print &quot;rbo is not added as collaborator to Pithub\n&quot;;
    }
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List  <pre>    GET /repos/:user/:repo/collaborators
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Collaborators-&gt;new;
    my $result = $c-&gt;list(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h3>remove</h3>
<dl> 
<dt>•</dt> 
<dd>Remove collaborator  <pre>    DELETE /repos/:user/:repo/collaborators/:user
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Collaborators-&gt;new;
    my $result = $c-&gt;remove(
        user         =&gt; 'plu',
        repo         =&gt; 'Pithub',
        collaborator =&gt; 'rbo',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
