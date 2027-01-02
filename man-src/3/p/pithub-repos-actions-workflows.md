---
title: "Pithub::Repos::Actions::Workflows(3)"
name: "pithub-repos-actions-workflows"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-actions-workflows/"
description: "Pithub::Repos::Actions::Workflows – Github v3 Repo Actions Workflows API"
---

<p>Pithub::Repos::Actions::Workflows – Github v3 Repo Actions Workflows API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>DESCRIPTION</h2>
<p>This class is incomplete. It's currently missing support for &quot;dispatches&quot;, &quot;enable&quot; and &quot;timing&quot;. Please send patches for any additional functionality you may require.</p> <h2>METHODS</h2> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get a single workflow.  <pre>    GET /repos/:owner/:repo/actions/workflows/:id
    </pre> <p>Examples:</p>  <pre>    my $a      = Pithub::Repos::Actions::Workflows-&gt;new;
    my $result = $a-&gt;get(
        repo        =&gt; 'graylog2-server',
        user        =&gt; 'Graylog2',
        workflow_id =&gt; 81148,
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List workflows for a repo.  <pre>    GET /repos/:owner/:repo/actions/workflows
    </pre> <p>Examples:</p>  <pre>    my $a = Pithub::Repos::Actions::Workflows-&gt;new;
    my $result = $a-&gt;list(
        repo       =&gt; 'graylog2-server',
        user       =&gt; 'Graylog2',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
