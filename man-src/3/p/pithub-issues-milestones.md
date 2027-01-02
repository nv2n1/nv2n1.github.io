---
title: "Pithub::Issues::Milestones(3)"
name: "pithub-issues-milestones"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-issues-milestones/"
description: "Pithub::Issues::Milestones – Github v3 Issue Milestones API"
---

<p>Pithub::Issues::Milestones – Github v3 Issue Milestones API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a milestone  <pre>    POST /repos/:user/:repo/milestones
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Issues::Milestones-&gt;new;
    my $result = $m-&gt;create(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
        data =&gt; {
            description =&gt; 'String',
            due_on      =&gt; 'Time',
            state       =&gt; 'open or closed',
            title       =&gt; 'String'
        }
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a milestone  <pre>    DELETE /repos/:user/:repo/milestones/:id
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Issues::Milestones-&gt;new;
    my $result = $m-&gt;delete(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
        milestone_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single milestone  <pre>    GET /repos/:user/:repo/milestones/:id
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Issues::Milestones-&gt;new;
    my $result = $m-&gt;get(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
        milestone_id =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List milestones for an issue  <pre>    GET /repos/:user/:repo/milestones
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Issues::Milestones-&gt;new;
    my $result = $m-&gt;list(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Update a milestone  <pre>    PATCH /repos/:user/:repo/milestones/:id
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Issues::Milestones-&gt;new;
    my $result = $m-&gt;update(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
        data =&gt; {
            description =&gt; 'String',
            due_on      =&gt; 'Time',
            state       =&gt; 'open or closed',
            title       =&gt; 'String'
        }
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
