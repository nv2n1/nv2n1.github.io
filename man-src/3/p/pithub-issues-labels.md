---
title: "Pithub::Issues::Labels(3)"
name: "pithub-issues-labels"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-issues-labels/"
description: "Pithub::Issues::Labels – Github v3 Issue Labels API"
---

<p>Pithub::Issues::Labels – Github v3 Issue Labels API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>add</h3>
<dl> 
<dt>•</dt> 
<dd>Add labels to an issue  <pre>    POST /repos/:user/:repo/issues/:id/labels
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;add(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        issue_id =&gt; 1,
        data     =&gt; ['Label1', 'Label2'],
    );
    </pre> </dd>
</dl> <h3>create</h3>
<dl> 
<dt>•</dt> 
<dd>Create a label  <pre>    POST /repos/:user/:repo/labels
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;create(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
        data =&gt; {
            color =&gt; 'FFFFFF',
            name  =&gt; 'some label',
        }
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Delete a label  <pre>    DELETE /repos/:user/:repo/labels/:id
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;delete(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        label =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single label  <pre>    GET /repos/:user/:repo/labels/:id
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;get(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
        label =&gt; 1,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<ul> <li>List all labels for this repository  <pre>    GET /repos/:user/:repo/labels
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;list(
        repo =&gt; 'Pithub',
        user =&gt; 'plu'
    );
    </pre> </li> <li>List labels on an issue  <pre>    GET /repos/:user/:repo/issues/:id/labels
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;list(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        issue_id =&gt; 1,
    );
    </pre> </li> <li>Get labels for every issue in a milestone  <pre>    GET /repos/:user/:repo/milestones/:id/labels
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;get(
        repo         =&gt; 'Pithub',
        user         =&gt; 'plu',
        milestone_id =&gt; 1
    );
    </pre> </li>
</ul> <h3>remove</h3>
<ul> <li>Remove a label from an issue  <pre>    DELETE /repos/:user/:repo/issues/:id/labels/:id
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;delete(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        issue_id =&gt; 1,
        label =&gt; 1,
    );
    </pre> </li> <li>Remove all labels from an issue  <pre>    DELETE /repos/:user/:repo/issues/:id/labels
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;delete(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        issue_id =&gt; 1,
    );
    </pre> </li>
</ul> <h3>replace</h3>
<dl> 
<dt>•</dt> 
<dd>Replace all labels for an issue  <pre>    PUT /repos/:user/:repo/issues/:id/labels
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;replace(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        issue_id =&gt; 1,
        data     =&gt; [qw(label3 label4)],
    );
    </pre> </dd>
</dl> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Update a label  <pre>    PATCH /repos/:user/:repo/labels/:id
    </pre> <p>Examples:</p>  <pre>    my $l = Pithub::Issues::Labels-&gt;new;
    my $result = $l-&gt;update(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        label =&gt; 1,
        data     =&gt; {
            color =&gt; 'FFFFFF',
            name  =&gt; 'API',
        }
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
