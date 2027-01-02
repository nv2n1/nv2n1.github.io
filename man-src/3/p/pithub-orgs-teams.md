---
title: "Pithub::Orgs::Teams(3)"
name: "pithub-orgs-teams"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-orgs-teams/"
description: "Pithub::Orgs::Teams – Github v3 Org Teams API"
---

<p>Pithub::Orgs::Teams – Github v3 Org Teams API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>METHODS</h2> <h3>add_member</h3>
<p>The &quot;Add team member&quot; API (described below) is deprecated and is scheduled for removal in the next major version of the API. We recommend using the Add team membership API instead. It allows you to invite new organization members to your teams.</p><p>In order to add a user to a team, the authenticated user must have 'admin' permissions to the team or be an owner of the org that the team is associated with.</p>

<pre>    PUT /teams/:id/members/:user
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;add_member(
        team_id =&gt; 1,
        user    =&gt; 'plu',
    );
</pre> <h3>add_membership</h3>
<p>If the user is already a member of the team's organization, this endpoint will add the user to the team. In order to add a membership between an organization member and a team, the authenticated user must be an organization owner or a maintainer of the team.</p>
<pre>    PUT /teams/:id/memberships/:user
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;add_membership(
        team_id =&gt; 1,
        user    =&gt; 'plu',
        data    =&gt; {
            role =&gt; 'member',
        }
    );
</pre> <h3>add_repo</h3>
<p>In order to add a repo to a team, the authenticated user must be an owner of the org that the team is associated with.</p>
<pre>    PUT /teams/:id/repos/:repo
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;add_repo(
        team_id =&gt; 1,
        repo    =&gt; 'some_repo',
        org =&gt; 'our_organization',
    );
</pre> <h3>create</h3>
<p>In order to create a team, the authenticated user must be an owner of the given organization.</p>
<pre>    POST /orgs/:org/teams
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;create(
        org  =&gt; 'CPAN-API',
        data =&gt; {
            name       =&gt; 'new team',
            permission =&gt; 'push',
            repo_names =&gt; ['github/dotfiles']
        }
    );
</pre> <h3>delete</h3>
<p>In order to delete a team, the authenticated user must be an owner of the org that the team is associated with.</p>
<pre>    DELETE /teams/:id
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;delete( team_id =&gt; 1 );
</pre> <h3>get</h3>
<p>Get team</p>
<pre>    GET /teams/:id
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;get( team_id =&gt; 1 );
</pre> <h3>has_repo</h3>
<p>Get team repo</p>
<pre>    GET /teams/:id/repos/:repo
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;has_repo(
        team_id =&gt; 1,
        repo    =&gt; 'some_repo',
    );
</pre> <h3>is_member</h3>
<p>In order to get if a user is a member of a team, the authenticated user must be a member of the team.</p>
<pre>    GET /teams/:id/members/:user
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;is_member(
        team_id =&gt; 1,
        user    =&gt; 'plu',
    );
</pre> <h3>list</h3>
<p>List teams</p>
<pre>    GET /orgs/:org/teams
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;list( org =&gt; 'CPAN-API' );
</pre> <h3>list_members</h3>
<p>In order to list members in a team, the authenticated user must be a member of the team.</p>
<pre>    GET /teams/:id/members
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;list_members( team_id =&gt; 1 );
</pre> <h3>list_repos</h3>
<p>List team repos</p>
<pre>    GET /teams/:id/repos
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;list_repos( team_id =&gt; 1 );
</pre> <h3>remove_member</h3>
<p>The &quot;Remove team member&quot; API (described below) is deprecated and is scheduled for removal in the next major version of the API. We recommend using the Remove team membership API instead. It allows you to remove both active and pending memberships.</p><p>In order to remove a user from a team, the authenticated user must have 'admin' permissions to the team or be an owner of the org that the team is associated with. NOTE: This does not delete the user, it just remove them from the team.</p>

<pre>    DELETE /teams/:id/members/:user
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;remove_member(
        team_id =&gt; 1,
        user    =&gt; 'plu',
    );
</pre> <h3>remove_membership</h3>
<p>In order to remove a membership between a user and a team, the authenticated user must have 'admin' permissions to the team or be an owner of the organization that the team is associated with. NOTE: This does not delete the user, it just removes their membership from the team.</p>
<pre>    DELETE /teams/:id/memberships/:user
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;remove_membership(
        team_id =&gt; 1,
        user    =&gt; 'plu',
    );
</pre> <h3>remove_repo</h3>
<p>In order to remove a repo from a team, the authenticated user must be an owner of the org that the team is associated with.</p>
<pre>    DELETE /teams/:id/repos/:repo
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;remove_repo(
        team_id =&gt; 1,
        repo    =&gt; 'some_repo',
    );
</pre> <h3>update</h3>
<p>In order to edit a team, the authenticated user must be an owner of the org that the team is associated with.</p>
<pre>    PATCH /teams/:id
</pre>
<p>Examples:</p>

<pre>    my $t = Pithub::Orgs::Teams-&gt;new;
    my $result = $t-&gt;update(
        team_id =&gt; 1,
        data    =&gt; {
            name       =&gt; 'new team name',
            permission =&gt; 'push',
        }
    );
</pre> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
