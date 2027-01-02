---
title: "Pithub::PullRequests::Reviewers(3)"
name: "pithub-pullrequests-reviewers"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-pullrequests-reviewers/"
description: "Pithub::PullRequests::Reviewers – Github v3 Pull Request Review Requests API"
---

<p>Pithub::PullRequests::Reviewers – Github v3 Pull Request Review Requests API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Remove requested reviewers  <pre>    DELETE /repos/:user/:repo/pulls/:id/requested_reviewers
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::PullRequests::Reviewers-&gt;new;
    my $result = $c-&gt;delete(
        repo            =&gt; 'Pithub',
        user            =&gt; 'plu',
        pull_request_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List requested_reviewers for a pull request  <pre>    GET /repos/:user/:repo/pulls/:id/requested_reviewers
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::PullRequests::Reviewers-&gt;new;
    my $result = $c-&gt;list(
        repo            =&gt; 'Pithub',
        user            =&gt; 'plu',
        pull_request_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Request reviewers for a pull request  <pre>    POST /repos/:user/:repo/pulls/:id/requested_reviewers
    </pre> <p>Examples:</p>  <pre>    my $c = Pithub::PullRequests::Reviewers-&gt;new;
    my $result = $c-&gt;update(
        repo       =&gt; 'Pithub',
        user       =&gt; 'plu',
        pull_request_id =&gt; 1,
        data       =&gt; { reviewers =&gt; ['octocat'] },
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
