---
title: "Pithub::PullRequests(3)"
name: "pithub-pullrequests"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-pullrequests/"
description: "Pithub::PullRequests – Github v3 Pull Requests API"
---

<p>Pithub::PullRequests – Github v3 Pull Requests API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>comments</h3>
<p>Provides access to Pithub::PullRequests::Comments.</p> <h3>reviewers</h3>
<p>Provides access to Pithub::PullRequests::Reviewers.</p> <h3>commits</h3>
<dl> 
<dt>•</dt> 
<dd>List commits on a pull request  <pre>    GET /repos/:user/:repo/pulls/:id/commits
    </pre> <p>Examples:</p>  <pre>    my $p = Pithub::PullRequests-&gt;new;
    my $result = $p-&gt;commits(
        user            =&gt; 'plu',
        repo            =&gt; 'Pithub',
        pull_request_id =&gt; 1
    );
    </pre> </dd>
</dl> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a pull request  <pre>    POST /repos/:user/:repo/pulls
    </pre> <p>Examples:</p>  <pre>    my $p = Pithub::PullRequests-&gt;new;
    my $result = $p-&gt;create(
        user   =&gt; 'plu',
        repo =&gt; 'Pithub',
        data   =&gt; {
            base  =&gt; 'master',
            body  =&gt; 'Please pull this in!',
            head  =&gt; 'octocat:new-feature',
            title =&gt; 'Amazing new feature',
        }
    );
    </pre> </dd>
</dl> <h3>files</h3>
<dl> 
<dt>•</dt> 
<dd>List pull requests files  <pre>    GET /repos/:user/:repo/pulls/:id/files
    </pre> <p>Examples:</p>  <pre>    my $p = Pithub::PullRequests-&gt;new;
    my $result = $p-&gt;files(
        user            =&gt; 'plu',
        repo            =&gt; 'Pithub',
        pull_request_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single pull request  <pre>    GET /repos/:user/:repo/pulls/:id
    </pre> <p>Examples:</p>  <pre>    my $p = Pithub::PullRequests-&gt;new;
    my $result = $p-&gt;get(
        user            =&gt; 'plu',
        repo            =&gt; 'Pithub',
        pull_request_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>is_merged</h3>
<dl> 
<dt>•</dt> 
<dd>Get if a pull request has been merged  <pre>    GET /repos/:user/:repo/pulls/:id/merge
    </pre> <p>Examples:</p>  <pre>    my $p = Pithub::PullRequests-&gt;new;
    my $result = $p-&gt;is_merged(
        user            =&gt; 'plu',
        repo            =&gt; 'Pithub',
        pull_request_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List pull requests  <pre>    GET /repos/:user/:repo/pulls
    </pre> <p>Examples:</p>  <pre>    my $p = Pithub::PullRequests-&gt;new;
    my $result = $p-&gt;list(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        page =&gt; 2,
            # Defaults to page 1. Note that the GitHub API returns (a
            # maximum of) 100 results per page.
        state =&gt; 'open',
            # Defaults to 'open', other options are 'closed' and 'all'
    );
    </pre> </dd>
</dl> <h3>merge</h3>
<dl> 
<dt>•</dt> 
<dd>Merge a pull request  <pre>    PUT /repos/:user/:repo/pulls/:id/merge
    </pre> <p>Examples:</p>  <pre>    my $p = Pithub::PullRequests-&gt;new;
    my $result = $p-&gt;merge(
        user            =&gt; 'plu',
        repo            =&gt; 'Pithub',
        pull_request_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Update a pull request  <pre>    PATCH /repos/:user/:repo/pulls/:id
    </pre> <p>Examples:</p>  <pre>    my $p = Pithub::PullRequests-&gt;new;
    my $result = $p-&gt;update(
        user            =&gt; 'plu',
        repo            =&gt; 'Pithub',
        pull_request_id =&gt; 1,
        data            =&gt; {
            base  =&gt; 'master',
            body  =&gt; 'Please pull this in!',
            head  =&gt; 'octocat:new-feature',
            title =&gt; 'Amazing new feature',
        }
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
