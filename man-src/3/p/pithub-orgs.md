---
title: "Pithub::Orgs(3)"
name: "pithub-orgs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-orgs/"
description: "Pithub::Orgs – Github v3 Orgs API"
---

<p>Pithub::Orgs – Github v3 Orgs API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>get</h3>
<dl> 
<dt>•</dt> 
<dd>Get an organization  <pre>    GET /orgs/:org
    </pre> <p>Examples:</p>  <pre>    my $o = Pithub::Orgs-&gt;new;
    my $result = $o-&gt;get( org =&gt; 'CPAN-API' );
    </pre> </dd>
</dl> <h3>list</h3>
<ul> <li>List all public organizations for a user.  <pre>    GET /users/:user/orgs
    </pre> <p>Examples:</p>  <pre>    my $o = Pithub::Orgs-&gt;new;
    my $result = $o-&gt;list( user =&gt; 'plu' );
    </pre> </li> <li>List public and private organizations for the authenticated user.  <pre>    GET /user/orgs
    </pre> <p>Examples:</p>  <pre>    my $o = Pithub::Orgs-&gt;new;
    my $result = $o-&gt;list;
    </pre> </li>
</ul> <h3>members</h3>
<p>Provides access to Pithub::Orgs::Members.</p> <h3>teams</h3>
<p>Provides access to Pithub::Orgs::Teams.</p> <h3>update</h3>
<dl> 
<dt>•</dt> 
<dd>Edit an organization  <pre>    PATCH /orgs/:org
    </pre> <p>Examples:</p>  <pre>    my $o = Pithub::Orgs-&gt;new;
    my $result = $o-&gt;update(
        org  =&gt; 'CPAN-API',
        data =&gt; {
            billing_email =&gt; 'support@github.com',
            blog          =&gt; 'https://github.com/blog',
            company       =&gt; 'GitHub',
            email         =&gt; 'support@github.com',
            location      =&gt; 'San Francisco',
            name          =&gt; 'github',
        }
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
