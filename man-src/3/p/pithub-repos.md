---
title: "Pithub::Repos(3)"
name: "pithub-repos"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos/"
description: "Pithub::Repos – Github v3 Repos API"
---

<p>Pithub::Repos – Github v3 Repos API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>actions</h3>
<p>Provides access to Pithub::Repos::Actions.</p> <h3>branch</h3>
<p>Get information about a single branch.</p>

<pre>    GET /repos/:owner/:repo/branches/:branch
</pre>
<p>Example:</p>

<pre>    my $result = Pithub-&gt;new-&gt;branch(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        branch =&gt; &quot;master&quot;
    );
</pre>
<p>See also branches to get a list of all branches.</p> <h3>branches</h3>
<dl> 
<dt>•</dt> 
<dd>List Branches  <pre>    GET /repos/:user/:repo/branches
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;branches( user =&gt; 'plu', repo =&gt; 'Pithub' );
    </pre> <p>See also branch to get information about a single branch.</p> </dd>
</dl> <h3>rename_branch</h3>
<dl> 
<dt>•</dt> 
<dd>Rename a branch  <pre>    POST /repos/:user/:repo/branches/:branch/rename
    </pre> <p>Examples:</p>  <pre>    my $b = Pithub::Repos-&gt;new;
    my $result = $b-&gt;rename_branch(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        branch  =&gt; 'travis',
        data =&gt; { new_name =&gt; 'travis-ci' }
    );
    </pre> </dd>
</dl> <h3>merge_branch</h3>
<dl> 
<dt>•</dt> 
<dd>Merge a branch  <pre>    POST /repos/:user/:repo/merges
    </pre> <p>Examples:</p>  <pre>    my $b = Pithub::Repos-&gt;new;
    my $result = $b-&gt;rename_branch(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; { base =&gt; 'master', head =&gt; 'travis', message =&gt; 'My commit message' }
    );
    </pre> </dd>
</dl> <h3>collaborators</h3>
<p>Provides access to Pithub::Repos::Collaborators.</p> <h3>commits</h3>
<p>Provides access to Pithub::Repos::Commits.</p> <h3>contents</h3>
<p>Provides access to Pithub::Repos::Contents.</p> <h3>contributors</h3>
<dl> 
<dt>•</dt> 
<dd>List contributors  <pre>    GET /repos/:user/:repo/contributors
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;contributors( user =&gt; 'plu', repo =&gt; 'Pithub' );
    </pre> </dd>
</dl> <h3>create</h3>
<ul> <li>Create a new repository for the authenticated user.  <pre>    POST /user/repos
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;create( data =&gt; { name =&gt; 'some-repo' } );
    </pre> </li> <li>Create a new repository in this organization. The authenticated user must be a member of this organization.  <pre>    POST /orgs/:org/repos
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;create(
        org  =&gt; 'CPAN-API',
        data =&gt; { name =&gt; 'some-repo' }
    );
    </pre> </li>
</ul> <h3>delete</h3>
<p>Delete a repository.</p>

<pre>    DELETE /repos/:owner/:repo
</pre> <h3>downloads</h3>
<p>Provides access to Pithub::Repos::Downloads.</p> <h3>forks</h3>
<p>Provides access to Pithub::Repos::Forks.</p> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a repo  <pre>    GET /repos/:user/:repo
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;get( user =&gt; 'plu', repo =&gt; 'Pithub' );
    </pre> </dd>
</dl> <h3>hooks</h3>
<p>Provides access to Pithub::Repos::Hooks.</p> <h3>issues</h3>
<p>Provides access to Pithub::Issues for this repo.</p> <h3>keys</h3>
<p>Provides access to Pithub::Repos::Keys.</p> <h3>languages</h3>
<dl> 
<dt>•</dt> 
<dd>List languages  <pre>    GET /repos/:user/:repo/languages
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;languages( user =&gt; 'plu', repo =&gt; 'Pithub' );
    </pre> </dd>
</dl> <h3>list</h3>
<ul> <li>List repositories for the authenticated user.  <pre>    GET /user/repos
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;list;
    </pre> </li> <li>List public repositories for the specified user.  <pre>    GET /users/:user/repos
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;list( user =&gt; 'plu' );
    </pre> </li> <li>List repositories for the specified org.  <pre>    GET /orgs/:org/repos
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;list( org =&gt; 'CPAN-API' );
    </pre> </li>
</ul> <h3>markdown</h3>
<p>Provides access to Pithub::Markdown setting the current repository as the default context. This also sets the mode to default to 'gfm'.</p> <h3>pull_requests</h3>
<p>Provides access to Pithub::PullRequests.</p> <h3>releases</h3>
<p>Provides access to Pithub::Repos::Releases.</p> <h3>starring</h3>
<p>Provides access to Pithub::Repos::Starring.</p> <h3>stats</h3>
<p>Provide access to Pithub::Repos::Stats.</p> <h3>statuses</h3>
<p>Provide access to Pithub::Repos::Statuses.</p> <h3>tags</h3>
<dl> 
<dt>•</dt> 
<dd>List Tags  <pre>    GET /repos/:user/:repo/tags
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;tags( user =&gt; 'plu', repo =&gt; 'Pithub' );
    </pre> </dd>
</dl> <h3>teams</h3>
<dl> 
<dt>•</dt> 
<dd>List Teams  <pre>    GET /repos/:user/:repo/teams
    </pre> <p>Examples:</p>  <pre>    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;teams( user =&gt; 'plu', repo =&gt; 'Pithub' );
    </pre> </dd>
</dl> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Edit  <pre>    PATCH /repos/:user/:repo
    </pre> <p>Examples:</p>  <pre>    # update a repo for the authenticated user
    my $repos  = Pithub::Repos-&gt;new;
    my $result = $repos-&gt;update(
        repo =&gt; 'Pithub',
        data =&gt; { description =&gt; 'Github API v3' },
    );
    </pre> </dd>
</dl> <h3>watching</h3>
<p>Provides access to Pithub::Repos::Watching.</p> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
