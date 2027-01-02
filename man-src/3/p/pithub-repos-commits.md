---
title: "Pithub::Repos::Commits(3)"
name: "pithub-repos-commits"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-commits/"
description: "Pithub::Repos::Commits – Github v3 Repo Commits API"
---

<p>Pithub::Repos::Commits – Github v3 Repo Commits API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>compare</h3>
<dl> 
<dt>•</dt> 
<dd>Compare two commits  <pre>    GET /repos/:user/:repo/compare/:base...:head
    </pre> <p>Examples:</p>  <pre>    my $c      = Pithub::Repos::Commits-&gt;new;
    my $result = $c-&gt;compare(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        base =&gt; 'v0.01008',
        head =&gt; ' master ',
    );
    </pre> </dd>
</dl> <h3>create_comment</h3>
<dl> 
<dt>•</dt> 
<dd>Create a commit comment  <pre>    POST /repos/:user/:repo/commits/:sha/comments
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Commits-&gt;new;
    my $result = $c-&gt;create_comment(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        sha  =&gt; 'df21b2660fb6',
        data =&gt; { body =&gt; 'some comment' },
    );
    </pre> </dd>
</dl> <h3>delete_comment</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a commit comment  <pre>    DELETE /repos/:user/:repo/comments/:id
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Commits-&gt;new;
    my $result = $c-&gt;delete_comment(
        user       =&gt; 'plu',
        repo       =&gt; 'Pithub',
        comment_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single commit  <pre>    GET /repos/:user/:repo/commits/:sha
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Commits-&gt;new;
    my $result = $c-&gt;get(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        sha  =&gt; 'df21b2660fb6',
    );
    </pre> </dd>
</dl> <h3>get_comment</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single commit comment  <pre>    GET /repos/:user/:repo/comments/:id
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Commits-&gt;new;
    my $result = $c-&gt;get_comment(
        user       =&gt; 'plu',
        repo       =&gt; 'Pithub',
        comment_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List commits on a repository  <pre>    GET /repos/:user/:repo/commits
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Commits-&gt;new;
    my $result = $c-&gt;list(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </dd>
</dl> <h3>list_comments</h3>
<ul> <li>List commit comments for a repository <p>Commit Comments leverage these custom mime types. You can read more about the use of mimes types in the API here. See also: &lt;http://developer.github.com/v3/mimes/&gt;.</p>  <pre>    GET /repos/:user/:repo/comments
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Commits-&gt;new;
    my $result = $c-&gt;list_comments(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
    );
    </pre> </li> <li>List comments for a single commit  <pre>    GET /repos/:user/:repo/commits/:sha/comments
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Commits-&gt;new;
    my $result = $c-&gt;list_comments(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        sha  =&gt; 'df21b2660fb6',
    );
    </pre> </li>
</ul> <h3>update_comment</h3>
<dl> 
<dt>•</dt> 
<dd>Update a commit comment  <pre>    PATCH /repos/:user/:repo/comments/:id
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::Repos::Commits-&gt;new;
    my $result = $c-&gt;update_comment(
        user       =&gt; 'plu',
        repo       =&gt; 'Pithub',
        comment_id =&gt; 1,
        data       =&gt; { body =&gt; 'updated comment' },
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
