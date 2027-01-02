---
title: "Net::GitHub::V3::Events(3)"
name: "net-github-v3-events"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-events/"
description: "Net::GitHub::V3::Events – GitHub Events API"
---

<p>Net::GitHub::V3::Events – GitHub Events API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $event = $gh-&gt;event;</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>Events</i></p>
<p>&lt;http://developer.github.com/v3/activity/events/&gt;</p>
<dl> 
<dt>events</dt> 
<dd> <pre>    my @events = $event-&gt;events();
    while (my $ne = $event-&gt;next_event) { ...; }
    </pre> </dd> 
<dt>repos_events</dt> 
 
<dt>issues_events</dt> 
 
<dt>networks_events</dt> 
<dd> <pre>    my @events = $event-&gt;repos_events($user, $repo);
    my @events = $event-&gt;issues_events($user, $repo);
    my @events = $event-&gt;networks_events($user, $repo);
    while (my $ur_event = $event-&gt;next_repos_event($user,$repo) { ...; }
    while (my $ur_event = $event-&gt;next_issues_event($user,$repo) { ...; }
    while (my $ur_event = $event-&gt;next_networks_event($user,$repo) { ...; }
    </pre> </dd> 
<dt>orgs_events</dt> 
<dd> <pre>    my @events = $event-&gt;orgs_events($org);
    while (my $org_event = $event-&gt;next_orgs_event) { ...; }
    </pre> </dd> 
<dt>user_received_events</dt> 
 
<dt>user_public_received_events</dt> 
 
<dt>user_events</dt> 
 
<dt>user_public_events</dt> 
<dd> <pre>    my @events = $event-&gt;user_received_events($user);
    my @events = $event-&gt;user_public_received_events($user);
    my @events = $event-&gt;user_events($user);
    my @events = $event-&gt;user_public_events($user);
    while (my $u_event = $event-&gt;next_user_received_event) { ...; }
    while (my $u_event = $event-&gt;next_user_public_received_event) { ...; }
    while (my $u_event = $event-&gt;next_user_event) { ...; }
    while (my $u_event = $event-&gt;next_user_public_event) { ...; }
    </pre> </dd> 
<dt>user_orgs_events</dt> 
<dd> <pre>    my @events = $event-&gt;user_orgs_events($user, $org);
    while (my $o_event = $event-&gt;next_org_event) { ...; }
    </pre> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>
