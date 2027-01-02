---
title: "Pithub::Orgs::Members(3)"
name: "pithub-orgs-members"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-orgs-members/"
description: "Pithub::Orgs::Members – Github v3 Org Members API"
---

<p>Pithub::Orgs::Members – Github v3 Org Members API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>conceal</h3>
<dl> 
<dt>•</dt> 
<dd>Conceal a user's membership  <pre>    DELETE /orgs/:org/public_members/:user
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Orgs::Members-&gt;new;
    my $result = $m-&gt;conceal(
        org  =&gt; 'CPAN-API',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>delete</h3>
<dl> 
<dt>•</dt> 
<dd>Removing a user from this list will remove them from all teams and they will no longer have any access to the organization's repositories.  <pre>    DELETE /orgs/:org/members/:user
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Orgs::Members-&gt;new;
    my $result = $m-&gt;delete(
        org  =&gt; 'CPAN-API',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>is_member</h3>
<dl> 
<dt>•</dt> 
<dd>Check if a user is a member of an organization  <pre>    GET /orgs/:org/members/:user
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Orgs::Members-&gt;new;
    my $result = $m-&gt;is_member(
        org  =&gt; 'CPAN-API',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>is_public</h3>
<dl> 
<dt>•</dt> 
<dd>Get if a user is a public member  <pre>    GET /orgs/:org/public_members/:user
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Orgs::Members-&gt;new;
    my $result = $m-&gt;is_public(
        org  =&gt; 'CPAN-API',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h3>list</h3>
<dl> 
<dt>•</dt> 
<dd>List all users who are members of an organization. A member is a user that belongs to at least 1 team in the organization. If the authenticated user is also a member of this organization then both concealed and public members will be returned. Otherwise only public members are returned.  <pre>    GET /orgs/:org/members
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Orgs::Members-&gt;new;
    my $result = $m-&gt;list( org =&gt; 'CPAN-API' );
    </pre> </dd>
</dl> <h3>list_public</h3>
<dl> 
<dt>•</dt> 
<dd>Members of an organization can choose to have their membership publicized or not.  <pre>    GET /orgs/:org/public_members
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Orgs::Members-&gt;new;
    my $result = $m-&gt;list_public( org =&gt; 'CPAN-API' );
    </pre> </dd>
</dl> <h3>publicize</h3>
<dl> 
<dt>•</dt> 
<dd>Publicize a user's membership  <pre>    PUT /orgs/:org/public_members/:user
    </pre> <p>Examples:</p>  <pre>    my $m = Pithub::Orgs::Members-&gt;new;
    my $result = $m-&gt;publicize(
        org  =&gt; 'CPAN-API',
        user =&gt; 'plu',
    );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
