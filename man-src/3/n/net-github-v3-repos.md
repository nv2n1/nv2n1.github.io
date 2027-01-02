---
title: "Net::GitHub::V3::Repos(3)"
name: "net-github-v3-repos"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-repos/"
description: "Net::GitHub::V3::Repos – GitHub Repos API"
---

<p>Net::GitHub::V3::Repos – GitHub Repos API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $repos = $gh-&gt;repos;
    # set :user/:repo for simple calls
    $repos-&gt;set_default_user_repo('fayland', 'perl-net-github');
    my @contributors = $repos-&gt;contributors; # don't need pass user and repos</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>Repos</i></p>
<p>&lt;http://developer.github.com/v3/repos/&gt;</p>
<dl> 
<dt>list</dt> 
 
<dt>list_all</dt> 
<dd> <pre>    # All public repositories on Github
    my @rp = $repos-&gt;list_all;
    # starting at id 500
    my @rp = $repos-&gt;list_all(500);
    </pre> </dd> 
<dt>list_user</dt> 
 
<dt>list_org</dt> 
<dd> <pre>    my @rp = $repos-&gt;list; # or my $rp = $repos-&gt;list;
    my @rp = $repos-&gt;list({
        type =&gt; 'private'
        sort =&gt; 'updated'
    });
    my @rp = $repos-&gt;list_user('c9s');
    my @rp = $repos-&gt;list_user('c9s', {
        type =&gt; 'member'
    });
    my @rp = $repos-&gt;list_org('perlchina');
    my @rp = $repos-&gt;list_org('perlchina', 'public');
    </pre> </dd> 
<dt>next_repo, next_all_repo, next_user_repo, next_org_repo</dt> 
<dd> <pre>    # Iterate over your repositories
    while (my $repo = $repos-&gt;next_repo) { ...; }
    # Iterate over all public repositories
    while (my $repo = $repos-&gt;next_all_repo(500)) { ...; }
    # Iterate over repositories of another user
    while (my $repo = $repos-&gt;next_user_repo('c9s')) { ...; }
    # Iterate over repositories of an organisation
    while (my $repo = $repos-&gt;next_org_repo('perlchina','public')) { ...; }
    </pre> </dd> 
<dt>create</dt> 
<dd> <pre>    # create for yourself
    my $rp = $repos-&gt;create( {
        &quot;name&quot; =&gt; &quot;Hello-World&quot;,
        &quot;description&quot; =&gt; &quot;This is your first repo&quot;,
        &quot;homepage&quot; =&gt; &quot;https://github.com&quot;
    } );
    # create for organization
    my $rp = $repos-&gt;create( {
        &quot;org&quot;  =&gt; &quot;perlchina&quot;, ## the organization
        &quot;name&quot; =&gt; &quot;Hello-World&quot;,
        &quot;description&quot; =&gt; &quot;This is your first repo&quot;,
        &quot;homepage&quot; =&gt; &quot;https://github.com&quot;
    } );
    </pre> </dd> 
<dt>get</dt> 
<dd> <pre>    my $rp = $repos-&gt;get('fayland', 'perl-net-github');
    </pre> </dd>
</dl>
<p><b>To ease the keyboard, we provied two ways to call any method which starts with :user/:repo</b></p>
<p>1. SET user/repos before call methods below</p>

<pre>    $gh-&gt;set_default_user_repo('fayland', 'perl-net-github'); # take effects for all $gh-&gt;
    $repos-&gt;set_default_user_repo('fayland', 'perl-net-github'); # only take effect to $gh-&gt;repos
    my @contributors = $repos-&gt;contributors;
</pre>
<p>2. If it is just for once, we can pass :user, :repo before any arguments</p>

<pre>    my @contributors = $repos-&gt;contributors($user, $repo);
</pre>
<dl> 
<dt>update</dt> 
<dd> <pre>    $repos-&gt;update({ homepage =&gt; 'https://metacpan.org/module/Net::GitHub' });
    </pre> </dd> 
<dt>delete</dt> 
<dd> <pre>    $repos-&gt;delete();
    </pre> </dd> 
<dt>contributors</dt> 
 
<dt>languages</dt> 
 
<dt>teams</dt> 
 
<dt>tags</dt> 
 
<dt>contributors</dt> 
<dd> <pre>    my @contributors = $repos-&gt;contributors;
    my @languages = $repos-&gt;languages;
    my @teams = $repos-&gt;teams;
    my @tags = $repos-&gt;tags;
    my @branches = $repos-&gt;branches;
    my $branch = $repos-&gt;branch('master');
    while (my $contributor = $repos-&gt;next_contributor) { ...; }
    while (my $team = $repos-&gt;next_team) { ... ; }
    while (my $tags = $repos-&gt;next_tag) { ... ; }
    </pre> </dd>
</dl>
<p><i>Repo Collaborators API</i></p>
<p>&lt;http://developer.github.com/v3/repos/collaborators/&gt;</p>
<dl> 
<dt>collaborators</dt> 
 
<dt>is_collaborator</dt> 
 
<dt>add_collaborator</dt> 
 
<dt>delete_collaborator</dt> 
<dd> <pre>    my @collaborators = $repos-&gt;collaborators;
    while (my $collaborator = $repos-&gt;next_collaborator) { ...; }
    my $is = $repos-&gt;is_collaborator('fayland');
    $repos-&gt;add_collaborator('fayland');
    $repos-&gt;delete_collaborator('fayland');
    </pre> </dd>
</dl>
<p><i>Commits API</i></p>
<p>&lt;http://developer.github.com/v3/repos/commits/&gt;</p>
<dl> 
<dt>commits</dt> 
 
<dt>commit</dt> 
<dd> <pre>    my @commits = $repos-&gt;commits;
    my @commits = $repos-&gt;commits({
        author =&gt; 'fayland'
    });
    my $commit  = $repos-&gt;commit($sha);
    while (my $commit = $repos-&gt;next_commit({...})) { ...; }
    </pre> </dd> 
<dt>comments</dt> 
 
<dt>commit_comments</dt> 
 
<dt>create_comment</dt> 
 
<dt>comment</dt> 
 
<dt>update_comment</dt> 
 
<dt>delete_comment</dt> 
<dd> <pre>    my @comments = $repos-&gt;comments;
    while (my $comment = $repos-&gt;next_comment) { ...; }
    my @comments = $repos-&gt;commit_comments($sha);
    while (my $comment = $repos-&gt;next_commit_comment($sha)) { ...; }
    my $comment  = $repos-&gt;create_comment($sha, {
        &quot;body&quot; =&gt; &quot;Nice change&quot;,
        &quot;commit_id&quot; =&gt; &quot;6dcb09b5b57875f334f61aebed695e2e4193db5e&quot;,
        &quot;line&quot; =&gt; 1,
        &quot;path&quot; =&gt; &quot;file1.txt&quot;,
        &quot;position&quot; =&gt; 4
    });
    my $comment = $repos-&gt;comment($comment_id);
    my $comment = $repos-&gt;update_comment($comment_id, {
        &quot;body&quot; =&gt; &quot;Nice change&quot;
    });
    my $st = $repos-&gt;delete_comment($comment_id);
    </pre> </dd> 
<dt>compare_commits</dt> 
<dd> <pre>    my $diffs = $repos-&gt;compare_commits($base, $head);
    </pre> </dd>
</dl>
<p><i>Forks API</i></p>
<p>&lt;http://developer.github.com/v3/repos/forks/&gt;</p>
<dl> 
<dt>forks</dt> 
 
<dt>create_fork</dt> 
<dd> <pre>    my @forks = $repos-&gt;forks;
    while (my $fork = $repos-&gt;next_fork) { ...; }
    my $fork = $repos-&gt;create_fork;
    my $fork = $repos-&gt;create_fork($org);
    </pre> </dd>
</dl>
<p><i>Repos Deploy Keys API</i></p>
<p>&lt;http://developer.github.com/v3/repos/keys/&gt;</p>
<dl> 
<dt>keys</dt> 
 
<dt>key</dt> 
 
<dt>create_key</dt> 
 
<dt>update_key</dt> 
 
<dt>delete_key</dt> 
<dd> <pre>    my @keys = $repos-&gt;keys;
    while (my $key = $repos-&gt;next_key) { ...; }
    my $key  = $repos-&gt;key($key_id); # get key
    $repos-&gt;create_key( {
        title =&gt; 'title',
        key   =&gt; $key
    } );
    $repos-&gt;update_key($key_id, {
        title =&gt; $title,
        key   =&gt; $key
    });
    $repos-&gt;delete_key($key_id);
    </pre> </dd>
</dl>
<p><i>Repo Watching API</i></p>
<p>&lt;http://developer.github.com/v3/repos/watching/&gt;</p>
<dl> 
<dt>watchers</dt> 
<dd> <pre>    my @watchers = $repos-&gt;watchers;
    while (my $watcher = $repos-&gt;next_watcher) { ...; }
    </pre> </dd> 
<dt>watched</dt> 
<dd> <pre>    my @repos = $repos-&gt;watched; # what I watched
    my @repos = $repos-&gt;watched('c9s');
    </pre> </dd> 
<dt>is_watching</dt> 
<dd> <pre>    my $is_watching = $repos-&gt;is_watching;
    my $is_watching = $repos-&gt;is_watching('fayland', 'perl-net-github');
    </pre> </dd> 
<dt>watch</dt> 
 
<dt>unwatch</dt> 
<dd> <pre>    my $st = $repos-&gt;watch();
    my $st = $repos-&gt;watch('fayland', 'perl-net-github');
    my $st = $repos-&gt;unwatch();
    my $st = $repos-&gt;unwatch('fayland', 'perl-net-github');
    </pre> </dd>
</dl>
<p><i>Subscriptions</i></p>
<p>Github changed the ideas of Watchers (stars) and Subscriptions (new watchers).</p>

<pre>    https://github.com/blog/1204-notifications-stars
</pre>
<p>The Watchers code in this module predates the terminology change, so the new Watcher methods use the GitHub 'subscription' terminology.</p>
<dl> 
<dt>subscribers</dt> 
<dd>Returns a list of subscriber data hashes.</dd> 
<dt>next_subscriber</dt> 
<dd>Returns the next subscriber in the list, or undef if there are no more subscribers.</dd> 
<dt>is_subscribed</dt> 
<dd>Returns true or false if you are subscribed  <pre>    $repos-&gt;is_subscribed();
    $repos-&gt;is_subscribed('fayland','perl-net-github');
    </pre> </dd> 
<dt>subscription</dt> 
<dd>Returns more information about your subscription to a repo. is_subscribed is a shortcut to calling this and checking for subscribed =&gt; 1.</dd> 
<dt>subscribe</dt> 
<dd>Required argument telling github if you want to subscribe or if you want to ignore mentions. If you want to change from subscribed to ignores you need to unsubscribe first.  <pre>    $repos-&gt;subscribe('fayland','perl-net-github', { subscribed =&gt; 1 })
    $repos-&gt;subscribe('fayland','perl-net-github', { ignored =&gt; 1 })
    </pre> </dd> 
<dt>unsubscribe</dt> 
<dd> <pre>    $repos-&gt;unsubscribe('fayland','perl-net-github');
    </pre> </dd>
</dl>
<p><i>Hooks API</i></p>
<p>&lt;http://developer.github.com/v3/repos/hooks/&gt;</p>
<dl> 
<dt>hooks</dt> 
 
<dt>next_hook</dt> 
 
<dt>hook</dt> 
 
<dt>create_hook</dt> 
 
<dt>update_hook</dt> 
 
<dt>test_hook</dt> 
 
<dt>delete_hook</dt> 
<dd> <pre>    my @hooks = $repos-&gt;hooks;
    while (my $hook = $repos-&gt;next_hook) { ...; }
    my $hook  = $repos-&gt;hook($hook_id);
    my $hook  = $repos-&gt;create_hook($hook_hash);
    my $hook  = $repos-&gt;update_hook($hook_id, $new_hook_hash);
    my $st    = $repos-&gt;test_hook($hook_id);
    my $st    = $repos-&gt;delete_hook($hook_id);
    </pre> </dd>
</dl>
<p><i>Repo Merging API</i></p>
<p>&lt;http://developer.github.com/v3/repos/merging/&gt;</p>
<dl> 
<dt>merges</dt> 
<dd> <pre>    my $status = $repos-&gt;merges( {
        &quot;base&quot; =&gt; &quot;master&quot;,
        &quot;head&quot; =&gt; &quot;cool_feature&quot;,
        &quot;commit_message&quot; =&gt; &quot;Shipped cool_feature!&quot;
    } );
    </pre> </dd>
</dl>
<p><i>Repo Statuses API</i></p>
<p>&lt;http://developer.github.com/v3/repos/statuses/&gt;</p>
<dl> 
<dt>list_statuses</dt> 
<dd> <pre>    $gh-&gt;set_default_user_repo('fayland', 'perl-net-github');
    my @statuses = $repos-&gt;lists_statuses($sha);
    </pre> <p>Or:</p>  <pre>    my @statuses = $repos-&gt;list_statuses('fayland', 'perl-net-github', $sha);
    </pre> </dd> 
<dt>next_status</dt> 
<dd> <pre>    while (my $status = $repos-&gt;next_status($sha)) { ...; }
    </pre> </dd> 
<dt>create_status</dt> 
<dd> <pre>    $gh-&gt;set_default_user_repo('fayland', 'perl-net-github');
    my %payload = {
        &quot;state&quot;       =&gt; &quot;success&quot;,
        &quot;target_url&quot;  =&gt; &quot;https://example.com/build/status&quot;,
        &quot;description&quot; =&gt; &quot;The build succeeded!&quot;,
        &quot;context&quot;     =&gt; &quot;build/status&quot;
    };
    my $status = $repos-&gt;create_status($sha, %payload);
    </pre> <p>Or:</p>  <pre>    my %payload = {
        &quot;state&quot;       =&gt; &quot;success&quot;,
        &quot;target_url&quot;  =&gt; &quot;https://example.com/build/status&quot;,
        &quot;description&quot; =&gt; &quot;The build succeeded!&quot;,
        &quot;context&quot;     =&gt; &quot;build/status&quot;
    };
    my $status = $repos-&gt;create_status(
        'fayland', 'perl-net-github', $sha, %payload
    );
    </pre> </dd>
</dl>
<p><i>Repo Releases API</i></p>
<p>&lt;http://developer.github.com/v3/repos/releases/&gt;</p>
<dl> 
<dt>releases</dt> 
<dd> <pre>    my @releases = $repos-&gt;releases();
    while (my $release = $repos-&gt;next_release) { ...; }
    </pre> </dd> 
<dt>release</dt> 
<dd> <pre>    my $release = $repos-&gt;release($release_id);
    </pre> </dd> 
<dt>create_release</dt> 
<dd> <pre>    my $release = $repos-&gt;create_release({
      &quot;tag_name&quot; =&gt; &quot;v1.0.0&quot;,
      &quot;target_commitish&quot; =&gt; &quot;master&quot;,
      &quot;name&quot; =&gt; &quot;v1.0.0&quot;,
      &quot;body&quot; =&gt; &quot;Description of the release&quot;,
      &quot;draft&quot; =&gt; \1,
    });
    </pre> </dd> 
<dt>update_release</dt> 
<dd> <pre>    my $release = $repos-&gt;update_release($release_id, {
      &quot;tag_name&quot; =&gt; &quot;v1.0.0&quot;,
      &quot;target_commitish&quot; =&gt; &quot;master&quot;,
      &quot;name&quot; =&gt; &quot;v1.0.0&quot;,
      &quot;body&quot; =&gt; &quot;Description of the release&quot;,
    });
    </pre> </dd> 
<dt>delete_release</dt> 
<dd> <pre>    $repos-&gt;delete_release($release_id);
    </pre> </dd> 
<dt>release_assets</dt> 
<dd> <pre>    my @release_assets = $repos-&gt;release_assets($release_id);
    while (my $asset = $repos-&gt;next_release_asset($release_id)) { ...; }
    </pre> </dd> 
<dt>upload_asset</dt> 
<dd> <pre>    my $asset = $repos-&gt;upload_asset($release_id, $name, $content_type, $file_content);
    </pre> <p>Check examples/upload_asset.pl for a working example.</p> </dd> 
<dt>release_asset</dt> 
<dd> <pre>    my $release_asset = $repos-&gt;release_asset($release_id, $asset_id);
    </pre> </dd> 
<dt>update_release_asset</dt> 
<dd> <pre>    my $release_asset = $repos-&gt;update_release_asset($release_id, $asset_id, {
        name&quot; =&gt; &quot;foo-1.0.0-osx.zip&quot;,
        &quot;label&quot; =&gt; &quot;Mac binary&quot;
    });
    </pre> </dd> 
<dt>delete_release_asset</dt> 
<dd> <pre>    my $ok = $repos-&gt;delete_release_asset($release_id, $asset_id);
    </pre> </dd>
</dl>
<p><i>Contents API</i></p>
<p>&lt;https://developer.github.com/v3/repos/contents/&gt;</p>
<dl> 
<dt>get_content</dt> 
<dd>Gets the contents of a file or directory in a repository. Specify the file path or directory in $path. If you omit $path, you will receive the contents of all files in the repository.  <pre>    my $response = $repos-&gt;get_content( $owner, $repo, $path )
        or
        $repos-&gt;get_content(
            { owner =&gt; $owner,  repo =&gt; $repo, path =&gt; $path },
         )
        or
        $repos-&gt;get_content(
            { owner =&gt; $owner,  repo =&gt; $repo, path =&gt; $path },
            { ref =&gt; 'feature-branch' }
         )
    </pre> </dd>
</dl>
<p><i>Repo Deployment API</i></p>
<p>&lt;http://developer.github.com/v3/repos/deployments/&gt;</p>
<dl> 
<dt>list_deployments</dt> 
<dd> <pre>    my $response = $repos-&gt;list_deployments( $owner, $repo, {
        'ref' =&gt; 'feature-branch',
    });
    </pre> </dd> 
<dt>next_deployment</dt> 
<dd> <pre>    while (my $deployment = $repos-&gt;next_deployment( $owner, $repo, {
        'ref' =&gt; 'feature-branch',
    }) { ...; }
    </pre> </dd> 
<dt>create_deployment</dt> 
<dd> <pre>    my $response = $repos-&gt;create_deployment( $owner, $repo, {
      &quot;ref&quot; =&gt; 'feature-branch',
      &quot;description&quot; =&gt; &quot;deploying my new feature&quot;,
    });
    </pre> </dd> 
<dt>list_deployment_statuses</dt> 
<dd> <pre>    my $response = $repos-&gt;list_deployment_statuses( $owner, $repo, $deployment_id );
    </pre> </dd> 
<dt>next_deployment_status</dt> 
<dd> <pre>    while (my $status = next_deployment_status($o,$r,$id)) { ...; }
    </pre> </dd> 
<dt>create_deployment_status</dt> 
<dd> <pre>    my $response = $repos-&gt;create_deployment_status( $owner, $repo, $deployment_id, {
        &quot;state&quot;: &quot;success&quot;,
        &quot;target_url&quot;: &quot;https://example.com/deployment/42/output&quot;,
        &quot;description&quot;: &quot;Deployment finished successfully.&quot;
    });
    </pre> </dd>
</dl>
<p><i>Repo Statistics API</i></p>
<p>&lt;http://developer.github.com/v3/repos/statistics/&gt;</p>
<dl> 
<dt>contributor stats</dt> 
 
<dt>commit activity</dt> 
 
<dt>code frequency</dt> 
 
<dt>participation</dt> 
 
<dt>punch card</dt> 
<dd> <pre>    my $contributor_stats   = $repos-&gt;contributor_stats($owner, $repo);
    my $commit_activity     = $repos-&gt;commit_activity($owner, $repo);
    my $code_freq           = $repos-&gt;code_frequency($owner, $repo);
    my $participation       = $repos-&gt;participation($owner, $repo);
    my $punch_card          = $repos-&gt;punch_card($owner, $repo);
    </pre> </dd>
</dl>
<p><i>Branch Protection API</i></p>
<p>&lt;https://docs.github.com/en/rest/branches/branch-protection&gt;</p>
<dl> 
<dt>branch_protection</dt> 
<dd> <pre>    my $protection = $repos-&gt;branch_protection('fayland', 'perl-net-github', 'master');
    </pre> </dd> 
<dt>delete_branch_protection</dt> 
<dd> <pre>    $repos-&gt;delete_branch_protection('fayland', 'perl-net-github', 'master');
    </pre> </dd> 
<dt>update_branch_protection</dt> 
<dd> <pre>    $repos-&gt;update_branch_protection('fayland', 'perl-net-github', 'master', {
        allow_deletions =&gt; \0,
        allow_force_pushes =&gt; \0,
        block_creations =&gt; \1,
        enforce_admins =&gt; \1,
        required_conversation_resolution =&gt; \1,
        required_linear_history =&gt; \0,
        required_pull_request_reviews =&gt; {
            dismiss_stale_reviews =&gt; \1,
            require_code_owner_reviews =&gt; \1,
            required_approving_review_count =&gt; 2,
        },
        required_status_checks =&gt; {
            strict =&gt; \1,
            contexts =&gt; []
        },
        restrictions =&gt; undef,
    });
    </pre> </dd>
</dl> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>
