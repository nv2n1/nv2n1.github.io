---
title: "Net::GitHub::V3::Issues(3)"
name: "net-github-v3-issues"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-issues/"
description: "Net::GitHub::V3::Issues – GitHub Issues API"
---

<p>Net::GitHub::V3::Issues – GitHub Issues API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $issue = $gh-&gt;issue;</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>Issues</i></p>
<p>&lt;http://developer.github.com/v3/issues/&gt;</p>
<dl> 
<dt>issues</dt> 
<dd> <pre>    my @issues = $issue-&gt;issues();
    my @issues = $issue-&gt;issues(filter =&gt; 'assigned', state =&gt; 'open');
    while (my $next_issue = $issues-&gt;next_issue(...)) { ...; }
    </pre> <p>Returns issues assigned to the authenticated user.</p> </dd>
</dl>
<p><b>To ease the keyboard, we provied two ways to call any method which starts with :user/:repo</b></p>
<p>1. SET user/repo before call methods below</p>

<pre>    $gh-&gt;set_default_user_repo('fayland', 'perl-net-github'); # take effects for all $gh-&gt;
    $issue-&gt;set_default_user_repo('fayland', 'perl-net-github'); # only take effect to $gh-&gt;issue
    my @issues = $repos-&gt;issues;
</pre>
<p>2. If it is just for once, we can pass :user, :repo before any arguments</p>

<pre>    my @issues = $issue-&gt;repos_issues($user, $repo);
</pre>
<dl> 
<dt>repos_issues</dt> 
<dd> <pre>    my @issues = $issue-&gt;repos_issues;
    my @issues = $issue-&gt;repos_issues($user, $repos);
    my @issues = $issue-&gt;repos_issues( { state =&gt; 'open' } );
    my @issues = $issue-&gt;repos_issues($user, $repos, { state =&gt; 'open' } );
    while (my $r_issue = $issue-&gt;next_repos_issue(...)) { ...; }
    </pre> </dd> 
<dt>issue</dt> 
<dd> <pre>    my $issue = $issue-&gt;issue($issue_number);
    </pre> </dd> 
<dt>create_issue</dt> 
<dd> <pre>    my $isu = $issue-&gt;create_issue( {
        &quot;title&quot; =&gt; &quot;Found a bug&quot;,
        &quot;body&quot; =&gt; &quot;I'm having a problem with this.&quot;,
        &quot;assignee&quot; =&gt; &quot;octocat&quot;,
        &quot;milestone&quot; =&gt; 1,
        &quot;labels&quot; =&gt; [
            &quot;Label1&quot;,
            &quot;Label2&quot;
        ]
    } );
    </pre> </dd> 
<dt>update_issue</dt> 
<dd> <pre>    my $isu = $issue-&gt;update_issue( $issue_number, {
        state =&gt; 'closed'
    } );
    </pre> </dd>
</dl>
<p><i>Issue Comments API</i></p>
<p>&lt;http://developer.github.com/v3/issues/comments/&gt;</p>
<dl> 
<dt>comments</dt> 
 
<dt>comment</dt> 
 
<dt>create_comment</dt> 
 
<dt>update_comment</dt> 
 
<dt>delete_comment</dt> 
<dd> <pre>    my @comments = $issue-&gt;comments($issue_number);
    while (my $comment = $issue-&gt;next_comment($issue_number)) { ...; }
    my $comment  = $issue-&gt;comment($comment_id);
    my $comment  = $issue-&gt;create_comment($issue_number, {
        &quot;body&quot; =&gt; &quot;a new comment&quot;
    });
    my $comment = $issue-&gt;update_comment($comment_id, {
        &quot;body&quot; =&gt; &quot;Nice change&quot;
    });
    my $st = $issue-&gt;delete_comment($comment_id);
    </pre> </dd>
</dl>
<p><i>Issue Event API</i></p>
<p>&lt;http://developer.github.com/v3/issues/events/&gt;</p>
<dl> 
<dt>events</dt> 
 
<dt>repos_events</dt> 
<dd> <pre>    my @events = $issue-&gt;events($issue_number);
    while (my $event = $issue-&gt;next_event($issue_number)) { ...; }
    my @events = $issue-&gt;repos_events;
    while (my $r_event = $issue-&gt;next_repos_event) { ...; }
    my $event  = $issue-&gt;event($event_id);
    </pre> </dd>
</dl>
<p><i>Issue Labels API</i></p>
<p>&lt;http://developer.github.com/v3/issues/labels/&gt;</p>
<dl> 
<dt>labels</dt> 
 
<dt>label</dt> 
 
<dt>create_label</dt> 
 
<dt>update_label</dt> 
 
<dt>delete_label</dt> 
<dd> <pre>    my @labels = $issue-&gt;labels;
    while (my $label = $issue-&gt;next_label) { ...; }
    my $label  = $issue-&gt;label($label_name);
    my $label  = $issue-&gt;create_label( {
        &quot;name&quot; =&gt; &quot;API&quot;,
        &quot;color&quot; =&gt; &quot;FFFFFF&quot;
    } );
    my $label  = $issue-&gt;update_label( $label_name, {
        &quot;name&quot; =&gt; &quot;bugs&quot;,
        &quot;color&quot; =&gt; &quot;000000&quot;
    } );
    my $st = $issue-&gt;delete_label($label_name);
    </pre> </dd> 
<dt>issue_labels</dt> 
 
<dt>create_issue_label</dt> 
 
<dt>delete_issue_label</dt> 
 
<dt>replace_issue_label</dt> 
 
<dt>delete_issue_labels</dt> 
 
<dt>milestone_labels</dt> 
<dd> <pre>    my @labels = $issue-&gt;issue_labels($issue_number);
    my @labels = $issue-&gt;create_issue_label($issue_number, ['New Label']);
    my $st = $issue-&gt;delete_issue_label($issue_number, $label_name);
    my @labels = $issue-&gt;replace_issue_label($issue_number, ['New Label']);
    my $st = $issue-&gt;delete_issue_labels($issue_number);
    my @lables = $issue-&gt;milestone_labels($milestone_id);
    while (my $label = $issue-&gt;next_milestone_label($milestone_id)) { ...; }
    </pre> </dd>
</dl>
<p><i>Issue Milestones API</i></p>
<p>&lt;http://developer.github.com/v3/issues/milestones/&gt;</p>
<dl> 
<dt>milestones</dt> 
 
<dt>milestone</dt> 
 
<dt>create_milestone</dt> 
 
<dt>update_milestone</dt> 
 
<dt>delete_milestone</dt> 
<dd> <pre>    my @milestones = $issue-&gt;milestones;
    my @milestones = $issue-&gt;milestones( { state =&gt; 'open' } );
    while (my $milestone = $issue-&gt;next_milestone( ... )) { ...; }
    my $milestone  = $issue-&gt;milestone($milestone_id);
    my $milestone  = $issue-&gt;create_milestone( {
        &quot;title&quot; =&gt; &quot;String&quot;,
        &quot;state&quot; =&gt; &quot;open&quot;,
        &quot;description&quot; =&gt; &quot;String&quot;,
    } );
    my $milestone  = $issue-&gt;update_milestone( $milestone_id, {
        title =&gt; 'New Title'
    } );
    my $st = $issue-&gt;delete_milestone($milestone_id);
    </pre> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>
