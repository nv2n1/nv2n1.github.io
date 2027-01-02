---
title: "Net::GitHub::V3::Orgs(3)"
name: "net-github-v3-orgs"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-orgs/"
description: "Net::GitHub::V3::Orgs – GitHub Orgs API"
---

<p>Net::GitHub::V3::Orgs – GitHub Orgs API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $org = $gh-&gt;org;</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>Orgs</i></p>
<p>&lt;http://developer.github.com/v3/orgs/&gt;</p>
<dl> 
<dt>orgs</dt> 
<dd> <pre>    my @orgs = $org-&gt;orgs(); # /user/org
    my @orgs = $org-&gt;orgs( 'nothingmuch' ); # /users/:user/org
    while (my $o = $org-&gt;next_org) { ...; }
    </pre> </dd> 
<dt>org</dt> 
<dd> <pre>    my $org  = $org-&gt;org('perlchina');
    </pre> </dd> 
<dt>update_org</dt> 
<dd> <pre>    my $org  = $org-&gt;update_org($org_name, { name =&gt; 'new org name' });
    </pre> </dd>
</dl>
<p><i>Members</i></p>
<p>&lt;http://developer.github.com/v3/orgs/members/&gt;</p>
<dl> 
<dt>members</dt> 
 
<dt>is_member</dt> 
 
<dt>delete_member</dt> 
<dd> <pre>    my @members = $org-&gt;members('perlchina');
    while (my $m = $org-&gt;next_member) { ...; }
    my $is_member = $org-&gt;is_member('perlchina', 'fayland');
    my $st = $org-&gt;delete_member('perlchina', 'fayland');
    </pre> </dd> 
<dt>public_members</dt> 
 
<dt>is_public_member</dt> 
 
<dt>publicize_member</dt> 
 
<dt>conceal_member</dt> 
<dd> <pre>    my @members = $org-&gt;public_members('perlchina');
    while (my $public_member = $org-&gt;next_public_member) { ...; }
    my $is_public_member = $org-&gt;is_public_member('perlchina', 'fayland');
    my $st = $org-&gt;publicize_member('perlchina', 'fayland');
    my $st = $org-&gt;conceal_member('perlchina', 'fayland');
    </pre> </dd> 
<dt>owner_members</dt> 
<dd> <pre>    my @admins = $org-&gt;owner_members('perlchina');
    while (my $admin = $org-&gt;next_owner_member) { ...; }
    </pre> </dd> 
<dt>no_2fa_members</dt> 
<dd> <pre>    my @no_2fa_members = $org-&gt;no_2fa_members('perlchina');
    while (my $n2a_m = $org-&gt;next_no_2fa_member) { ...; }
    </pre> </dd> 
<dt>outside_collaborators</dt> 
<dd> <pre>    my @collaborators = $org-&gt;outside_collaborators('perlchina');
    while (my $helper = $org-&gt;next_outside_collaborator) { ...; }
    </pre> </dd> 
<dt>membership</dt> 
 
<dt>repos</dt> 
<dd>List all repositories for an organization. (can use pagination)  <pre>    my $first_100_repos = $org-&gt;repos( $organization_name );
    </pre> <p>Iterate over all repositories for an organization.</p>  <pre>    while (my $repo = $org-&gt;next_repos( 'Your-Org-Name' ) ) {
        # do something with $repo
        say $repo-&gt;{name};
        ...
    }
    $org-&gt;close_repos( 'Your-Org-Name' );
    </pre> </dd> 
<dt>update_membership</dt> 
 
<dt>delete_membership</dt> 
<dd> <pre>    my $membership = $org-&gt;membership( { org =&gt; 'perlchina', username =&gt; 'fayland' } );
    my $membership = $org-&gt;update_membership('perlchina', 'fayland', {
        role =&gt; 'admin',
    });
    my $st = $org-&gt;delete_membership('perlchina', 'fayland');
    </pre> </dd>
</dl>
<p><i>Org Teams API</i></p>
<p>&lt;http://developer.github.com/v3/orgs/teams/&gt;</p>
<dl> 
<dt>teams</dt> 
 
<dt>team</dt> 
 
<dt>create_team</dt> 
 
<dt>update_team</dt> 
 
<dt>delete_team</dt> 
<dd> <pre>    my @teams = $org-&gt;teams('perlchina');
    while (my $team = $org-&gt;next_team('perlchina')) { ...; }
    my $team  = $org-&gt;team($team_id);
    my $team  = $org-&gt;create_team('perlchina', {
        &quot;name&quot; =&gt; &quot;new team&quot;
    });
    my $team  = $org-&gt;update_team($team_id, {
        name =&gt; &quot;new team name&quot;
    });
    my $st = $org-&gt;delete_team($team_id);
    </pre> </dd> 
<dt>team_members</dt> 
 
<dt>is_team_member</dt> 
 
<dt>add_team_member</dt> 
 
<dt>delete_team_member</dt> 
<dd> <pre>    my @members = $org-&gt;team_members($team_id);
    while (my $member = $org-&gt;next_team_member($team_id)) { ...; }
    my $is_team_member = $org-&gt;is_team_member($team_id, 'fayland');
    my $st = $org-&gt;add_team_member($team_id, 'fayland');
    my $st = $org-&gt;delete_team_member($team_id, 'fayland');
    </pre> </dd> 
<dt>team_maintainers</dt> 
<dd> <pre>    my @maintainers = $org-&gt;team_maintainers($team_id);
    while (my $maintainer = $org-&gt;next_team_maintainer($team_id)) { ...; }
    </pre> </dd> 
<dt>team_repos</dt> 
 
<dt>is_team_repos</dt> 
 
<dt>add_team_repos</dt> 
 
<dt>delete_item_repos</dt> 
<dd> <pre>    my @repos = $org-&gt;team_repos($team_id);
    while (my $repo = $org-&gt;next_team_repo($team_id)) { ...; }
    my $is_team_repos = $org-&gt;is_team_repos($team_id, 'Hello-World');
    my $st = $org-&gt;add_team_repos($team_id, 'Hello-World');
    my $st = $org-&gt;add_team_repos($team_id, 'YoinkOrg/Hello-World', { permission =&gt; 'admin' });
    my $st = $org-&gt;add_team_repos($team_id, 'YoinkOrg/Hello-World', { permission =&gt; 'push' });
    my $st = $org-&gt;add_team_repos($team_id, 'YoinkOrg/Hello-World', { permission =&gt; 'pull' });
    my $st = $org-&gt;delete_team_repos($team_id, 'Hello-World');
    </pre> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>
