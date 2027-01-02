---
title: "Pithub::Repos::Hooks(3)"
name: "pithub-repos-hooks"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-hooks/"
description: "Pithub::Repos::Hooks – Github v3 Repo Hooks API"
---

<p>Pithub::Repos::Hooks – Github v3 Repo Hooks API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a hook  <pre>    POST /repos/:user/:repo/hooks
    </pre> <p>Examples:</p>  <pre>    my $hooks  = Pithub::Repos::Hooks-&gt;new;
    my $result = $hooks-&gt;create(
        user =&gt; 'plu',
        repo =&gt; 'Pithub',
        data =&gt; {
            name   =&gt; 'irc',
            active =&gt; 1,
            config =&gt; {
                server =&gt; 'irc.perl.org',
                port   =&gt; 6667,
                room   =&gt; 'pithub',
            },
        },
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a hook  <pre>    DELETE /repos/:user/:repo/hooks/:id
    </pre> <p>Examples:</p>  <pre>    my $hooks  = Pithub::Repos::Hooks-&gt;new;
    my $result = $hooks-&gt;delete(
        user    =&gt; 'plu',
        repo    =&gt; 'Pithub',
        hook_id =&gt; 5,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get single hook  <pre>    GET /repos/:user/:repo/hooks/:id
    </pre> <p>Examples:</p>  <pre>    my $hooks  = Pithub::Repos::Hooks-&gt;new;
    my $result = $hooks-&gt;get(
        user    =&gt; 'plu',
        repo    =&gt; 'Pithub',
        hook_id =&gt; 5,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List Hooks  <pre>    GET /repos/:user/:repo/hooks
    </pre> <p>Examples:</p>  <pre>    my $hooks  = Pithub::Repos::Hooks-&gt;new;
    my $result = $hooks-&gt;tags( user =&gt; 'plu', repo =&gt; 'Pithub' );
    </pre> </dd>
</dl> <h3>test</h3>
<dl> 
<dt>•</dt> 
<dd>Get single hook  <pre>    POST /repos/:user/:repo/hooks/:id/test
    </pre> <p>Examples:</p>  <pre>    my $hooks  = Pithub::Repos::Hooks-&gt;new;
    my $result = $hooks-&gt;test(
        user    =&gt; 'plu',
        repo    =&gt; 'Pithub',
        hook_id =&gt; 5,
    );
    </pre> </dd>
</dl> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Update/edit a hook  <pre>    PATCH /repos/:user/:repo/hooks/:id
    </pre> <p>Examples:</p>  <pre>    my $hooks  = Pithub::Repos::Hooks-&gt;new;
    my $result = $hooks-&gt;update(
        user    =&gt; 'plu',
        repo    =&gt; 'Pithub',
        hook_id =&gt; 5,
        data    =&gt; {
            name   =&gt; 'irc',
            active =&gt; 1,
            config =&gt; {
                server =&gt; 'irc.freenode.net',
                port   =&gt; 6667,
                room   =&gt; 'pithub',
            },
        },
    );
    </pre> </dd>
</dl> <h2>EVENTS</h2>
<p>Active hooks can be configured to trigger for one or more events. The default event is push. The available events are:</p>
<ul> <li>commit_comment - Any time a Commit is commented on.</li> <li>download - Any time a Download is added to the Repository.</li> <li>fork - Any time a Repository is forked.</li> <li>fork_apply - Any time a patch is applied to the Repository from the Fork Queue.</li> <li>gollum - Any time a Wiki page is updated.</li> <li>issues - Any time an Issue is opened or closed.</li> <li>issue_comment - Any time an Issue is commented on.</li> <li>member - Any time a User is added as a collaborator to a non-Organization Repository.</li> <li>public - Any time a Repository changes from private to public.</li> <li>pull_request - Any time a Pull Request is opened, closed, or synchronized (updated due to a new push in the branch that the pull request is tracking).</li> <li>push - Any git push to a Repository.</li> <li>watch - Any time a User watches the Repository.</li>
</ul> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
