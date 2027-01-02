---
title: "Pithub::PullRequests::Comments(3)"
name: "pithub-pullrequests-comments"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-pullrequests-comments/"
description: "Pithub::PullRequests::Comments – Github v3 Pull Request Comments API"
---

<p>Pithub::PullRequests::Comments – Github v3 Pull Request Comments API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a comment  <pre>    POST /repos/:user/:repo/pulls/:id/comments
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::PullRequests::Comments-&gt;new;
    my $result = $c-&gt;create(
        repo            =&gt; 'Pithub',
        user            =&gt; 'plu',
        pull_request_id =&gt; 1,
        data            =&gt; {
            body      =&gt; 'Nice change',
            commit_id =&gt; '6dcb09b5b57875f334f61aebed695e2e4193db5e',
            path      =&gt; 'file1.txt',
            position  =&gt; 4,
        }
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a comment  <pre>    DELETE /repos/:user/:repo/pulls/comments/:id
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::PullRequests::Comments-&gt;new;
    my $result = $c-&gt;delete(
        repo       =&gt; 'Pithub',
        user       =&gt; 'plu',
        comment_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single comment  <pre>    GET /repos/:user/:repo/pulls/comments/:id
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::PullRequests::Comments-&gt;new;
    my $result = $c-&gt;get(
        repo       =&gt; 'Pithub',
        user       =&gt; 'plu',
        comment_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List comments on a pull request  <pre>    GET /repos/:user/:repo/pulls/:id/comments
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::PullRequests::Comments-&gt;new;
    my $result = $c-&gt;list(
        repo            =&gt; 'Pithub',
        user            =&gt; 'plu',
        pull_request_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Edit a comment  <pre>    PATCH /repos/:user/:repo/pulls/comments/:id
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::PullRequests::Comments-&gt;new;
    my $result = $c-&gt;update(
        repo       =&gt; 'Pithub',
        user       =&gt; 'plu',
        comment_id =&gt; 1,
        data       =&gt; { body =&gt; 'some updated comment' },
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
