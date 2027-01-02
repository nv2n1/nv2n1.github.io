---
title: "Pithub::Repos::Statuses(3)"
name: "pithub-repos-statuses"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-repos-statuses/"
description: "Pithub::Repos::Statuses – Github v3 repos / statuses API"
---

<p>Pithub::Repos::Statuses – Github v3 repos / statuses API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>list</h3>
<p>Extra arguments</p>
<dl> 
<dt>•</dt> 
<dd>ref <p>The SHA, branch, or tag-name to get statuses for</p> </dd>
</dl>
<p>List statuses for a ref</p>

<pre>    GET /repos/:user/:repo/statuses/:ref
</pre>
<p>Examples:</p>

<pre>    my $statuses = Pithub::Repos::Statuses-&gt;new;
    my $result   = $statuses-&gt;list( ref =&gt; 'master' );
</pre> <h3>create</h3>
<p>Extra arguments</p>
<dl> 
<dt>state (required)</dt> 
<dd>The state of the status. Can be one of 'pending', 'success', 'error' or 'failure'.</dd> 
<dt>target_url</dt> 
<dd>This URL will be used to link from the status to some related page, for instance the build result for this specific SHA.</dd> 
<dt>description</dt> 
<dd>A short description of the status</dd>
</dl>
<p>Add a status to a SHA.</p>

<pre>    POST /repos/:user/:repo/statuses/:sha
</pre>
<p>Examples:</p>

<pre>    my $statuses = Pithub::Repos::Statuses-&gt;new;
    my $result   = $statuses-&gt;create( user =&gt; 'plu', repo =&gt; 'Pithub',
        sha =&gt; '0123456',
        data =&gt; {
            state =&gt; 'error',
            description =&gt; 'Build failed',
            target_url =&gt; 'https://travis-ci.org/some/url/0123456',
        },
    );
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
