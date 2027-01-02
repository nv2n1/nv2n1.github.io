---
title: "Pithub::Issues::Comments(3)"
name: "pithub-issues-comments"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-issues-comments/"
description: "Pithub::Issues::Comments – Github v3 Issue Comments API"
---

<p>Pithub::Issues::Comments – Github v3 Issue Comments API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a comment  <pre>    POST /repos/:user/:repo/issues/:id/comments
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Issues::Comments-&gt;new;
    my $result = $c-&gt;create(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        issue_id =&gt; 1,
        data     =&gt; { body =&gt; 'some comment' }
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a comment  <pre>    DELETE /repos/:user/:repo/issues/comments/:id
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Issues::Comments-&gt;new;
    my $result = $c-&gt;delete(
        repo       =&gt; 'Pithub',
        user       =&gt; 'plu',
        comment_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single comment  <pre>    GET /repos/:user/:repo/issues/comments/:id
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Issues::Comments-&gt;new;
    my $result = $c-&gt;get(
        repo       =&gt; 'Pithub',
        user       =&gt; 'plu',
        comment_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List comments on an issue  <pre>    GET /repos/:user/:repo/issues/:id/comments
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Issues::Comments-&gt;new;
    my $result = $c-&gt;list(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        issue_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Edit a comment  <pre>    PATCH /repos/:user/:repo/issues/comments/:id
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Issues::Comments-&gt;new;
    my $result = $c-&gt;update(
        repo       =&gt; 'Pithub',
        user       =&gt; 'plu',
        comment_id =&gt; 1,
        data       =&gt; { body =&gt; 'some comment' },
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
