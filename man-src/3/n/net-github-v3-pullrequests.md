---
title: "Net::GitHub::V3::PullRequests(3)"
name: "net-github-v3-pullrequests"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-pullrequests/"
description: "Net::GitHub::V3::PullRequests – GitHub Pull Requests API"
---

<p>Net::GitHub::V3::PullRequests – GitHub Pull Requests API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $pull_request = $gh-&gt;pull_request;</code></pre><h2>DESCRIPTION</h2>
<p><b>To ease the keyboard, we provied two ways to call any method which starts with :user/:repo</b></p>
<p>1. SET user/repos before call methods below</p>

<pre>    $gh-&gt;set_default_user_repo('fayland', 'perl-net-github'); # take effects for all $gh-&gt;
    $pull_request-&gt;set_default_user_repo('fayland', 'perl-net-github'); # only take effect to $gh-&gt;pull_request
    my @pulls = $pull_request-&gt;pulls();
</pre>
<p>2. If it is just for once, we can pass :user, :repo before any arguments</p>

<pre>    my @pulls = $pull_request-&gt;pulls($user, $repo);
</pre> <h3>METHODS</h3>
<p><i>Pull Requets</i></p>
<p>&lt;http://developer.github.com/v3/pulls/&gt;</p>
<dl> 
<dt>pulls</dt> 
<dd> <pre>    my @pulls = $pull_request-&gt;pulls();
    my @pulls = $pull_request-&gt;pulls( { state =&gt; 'open' } );
    while (my $pr = $pull_request-&gt;next_pull( { state =&gt; 'open' } )) { ...; }
    </pre> </dd> 
<dt>pull</dt> 
<dd> <pre>    my $pull  = $pull_request-&gt;pull($pull_number);
    </pre> </dd> 
<dt>create_pull</dt> 
 
<dt>update_pull</dt> 
<dd> <pre>    my $pull = $pull_request-&gt;create_pull( {
        &quot;title&quot; =&gt; &quot;Amazing new feature&quot;,
        &quot;body&quot; =&gt; &quot;Please pull this in!&quot;,
        &quot;head&quot; =&gt; &quot;octocat:new-feature&quot;,
        &quot;base&quot; =&gt; &quot;master&quot;
    } );
    my $pull = $pull_request-&gt;update_pull( $pull_number, $new_pull_data );
    </pre> </dd> 
<dt>commits</dt> 
 
<dt>files</dt> 
<dd> <pre>    my @commits = $pull_request-&gt;commits($pull_number);
    my @files   = $pull_request-&gt;files($pull_number);
    while (my $commit = $pull_request-&gt;next_commit($pull_number)) { ...; }
    while (my $file = $pull_request-&gt;next_file($pull_number)) { ...; }
    </pre> </dd> 
<dt>is_merged</dt> 
 
<dt>merge</dt> 
<dd> <pre>    my $is_merged = $pull_request-&gt;is_merged($pull_number);
    my $result    = $pull_request-&gt;merge($pull_number);
    </pre> </dd>
</dl>
<p><i>Pull Request Comments API</i></p>
<p>&lt;http://developer.github.com/v3/pulls/comments/&gt;</p>
<dl> 
<dt>comments</dt> 
 
<dt>comment</dt> 
 
<dt>create_comment</dt> 
 
<dt>update_comment</dt> 
 
<dt>delete_comment</dt> 
<dd> <pre>    my @comments = $pull_request-&gt;comments($pull_number);
    while (my $comment = $pull_request-&gt;next_comment($pull_number)) { ...; }
    my $comment  = $pull_request-&gt;comment($comment_id);
    my $comment  = $pull_request-&gt;create_comment($pull_number, {
        &quot;body&quot; =&gt; &quot;a new comment&quot;,
        commit_id =&gt; '586fe4be94c32248043b344e99fa15c72b40d1c2',
        path =&gt; 'test',
        position =&gt; 1,
    });
    my $comment = $pull_request-&gt;update_comment($comment_id, {
        &quot;body&quot; =&gt; &quot;Nice change&quot;
    });
    my $st = $pull_request-&gt;delete_comment($comment_id);
    </pre> </dd>
</dl>
<p><i>Pull Request Reviews API</i></p>
<p>&lt;http://developer.github.com/v3/pulls/reviews/&gt;</p>
<dl> 
<dt>reviews</dt> 
 
<dt>review</dt> 
 
<dt>create_review</dt> 
 
<dt>update_review</dt> 
 
<dt>delete_review</dt> 
<dd> <pre>    my @reviews = $pull_request-&gt;reviews($pull_number);
    while (my $review = $pull_request-&gt;next_review($pull_number)) { ...; }
    my $review  = $pull_request-&gt;review($review_id);
    my $review  = $pull_request-&gt;create_review($pull_number, {
        &quot;body&quot; =&gt; &quot;a new review&quot;,
        commit_id =&gt; '586fe4be94c32248043b344e99fa15c72b40d1c2',
        event =&gt; 'APPROVE',
    });
    my $review = $pull_request-&gt;update_review($review_id, {
        &quot;body&quot; =&gt; &quot;Nice change&quot;
    });
    my $st = $pull_request-&gt;delete_review($review_id);
    </pre> </dd>
</dl>
<p><i>Pull Request Review API</i></p>
<p>&lt;https://developer.github.com/v3/pulls/review_requests/&gt;</p>
<dl> 
<dt>reviewers</dt> 
 
<dt>add_reviewers</dt> 
 
<dt>delete_reviewers</dt> 
<dd> <pre>    my @reviewers = $pull_request-&gt;reviewers($pull_number);
    my $result = $pull_request-&gt;add_reviewers($pull_number, {
        reviewers =&gt; [$user1, $user2],
        team_reviewers =&gt; [$team1],
    );
    my $result = $pull_request-&gt;delete_reviewers($pull_number, {
        reviewers =&gt; [$user1, $user2],
        team_reviewers =&gt; [$team1],
    );
    </pre> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>
