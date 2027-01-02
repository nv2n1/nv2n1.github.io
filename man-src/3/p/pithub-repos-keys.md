---
title: "Pithub::Repos::Keys(3)"
name: "pithub-repos-keys"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-keys/"
description: "Pithub::Repos::Keys – Github v3 Repo Keys API"
---

<p>Pithub::Repos::Keys – Github v3 Repo Keys API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create  <pre>    POST /repos/:user/:repo/keys
    </pre> <p>Examples:</p>  <pre>    my $k = Pithub::Repos::Keys-&gt;new;
    my $result = $k-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; {
            title =&gt; 'some key',
            key   =&gt; 'ssh-rsa AAA...',
        },
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete  <pre>    DELETE /repos/:user/:repo/keys/:id
    </pre> <p>Examples:</p>  <pre>    my $k = Pithub::Repos::Keys-&gt;new;
    my $result = $k-&gt;delete(
        user   =&gt; 'plu',
        repo   =&gt; 'Pithub',
        key_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get  <pre>    GET /repos/:user/:repo/keys/:id
    </pre> <p>Examples:</p>  <pre>    my $k = Pithub::Repos::Keys-&gt;new;
    my $result = $k-&gt;get(
        user   =&gt; 'plu',
        repo   =&gt; 'Pithub',
        key_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List  <pre>    GET /repos/:user/:repo/keys
    </pre> <p>Examples:</p>  <pre>    my $k = Pithub::Repos::Keys-&gt;new;
    my $result = $k-&gt;list(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
