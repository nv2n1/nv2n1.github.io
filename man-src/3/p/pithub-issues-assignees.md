---
title: "Pithub::Issues::Assignees(3)"
name: "pithub-issues-assignees"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-issues-assignees/"
description: "Pithub::Issues::Assignees – Github v3 Issue Assignees API"
---

<p>Pithub::Issues::Assignees – Github v3 Issue Assignees API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>check</h3>
<dl> 
<dt>•</dt> 
<dd>You may also check to see if a particular user is an assignee for a repository.  <pre>    GET /repos/:user/:repo/assignees/:assignee
    </pre> <p>If the given assignee login belongs to an assignee for the repository, a 204 header with no content is returned.</p> <p>Examples:</p>  <pre>    my $c      = Pithub::Issues::Assignees-&gt;new;
    my $result = $c-&gt;check(
        repo     =&gt; 'Pithub',
        user     =&gt; 'plu',
        assignee =&gt; 'plu',
    );
    if ( $result-&gt;success ) {
        print &quot;plu is an assignee for the repo plu/Pithub.git&quot;;
    }
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>This call lists all the available assignees (owner + collaborators) to which issues may be assigned.  <pre>    GET /repos/:user/:repo/assignees
    </pre> <p>Examples:</p>  <pre>    my $c      = Pithub::Issues::Assignees-&gt;new;
    my $result = $c-&gt;list(
        repo =&gt; 'Pithub',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
