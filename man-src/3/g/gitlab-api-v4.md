---
title: "GitLab::API::v4(3)"
name: "gitlab-api-v4"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gitlab-api-v4/"
description: "GitLab::API::v4 – A complete GitLab API v4 client."
---

<p>GitLab::API::v4 – A complete GitLab API v4 client.</p> <h2>SYNOPSIS</h2>
<pre><code>    use GitLab::API::v4;
    
    my $api = GitLab::API::v4-&gt;new(
        url           =&gt; $v4_api_url,
        private_token =&gt; $token,
    );
    
    my $branches = $api-&gt;branches( $project_id );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a one-to-one interface with the GitLab API v4. Much is not documented here as it would just be duplicating GitLab's own API Documentation &lt;http://doc.gitlab.com/ce/api/README.html&gt;.</p>
<p>Note that this distribution also includes the gitlab-api-v4 command-line interface (CLI).</p> <h3>Upgrading</h3>
<p>If you are upgrading from GitLab::API::v3 make sure you read:</p>
<p>&lt;https://docs.gitlab.com/ce/api/v3_to_v4.html&gt;</p>
<p>Also, review the &quot;Changes&quot; file included in the distribution as it outlines the changes made to convert the v3 module to v4:</p>
<p>&lt;https://github.com/bluefeet/GitLab-API-v4/blob/master/Changes&gt;</p>
<p>Finally, be aware that many methods were added, removed, renamed, and/or altered. If you want to review exactly what was changed you can use GitHub's compare tool:</p>
<p>&lt;https://github.com/bluefeet/GitLab-API-v4/compare/72e384775c9570f60f8ef68dee3a1eecd347fb69...master&gt;</p>
<p>Or clone the repo and run this command:</p>
<p>&quot;git diff 72e384775c9570f60f8ef68dee3a1eecd347fb69..HEAD -- author/sections/&quot;</p> <h3>Credentials</h3>
<p>Authentication credentials may be defined by setting either the &quot;access_token&quot; or &quot;private_token&quot; arguments.</p>
<p>If no credentials are supplied then the client will be anonymous and greatly limited in what it can do with the API.</p>
<p>Extra care has been taken to hide the token arguments behind closures. This way, if you dump your api object, your tokens won't accidentally leak into places you don't want them to.</p> <h3>Constants</h3>
<p>The GitLab API, in rare cases, uses a hard-coded value to represent a state. To make life easier the GitLab::API::v4::Constants module exposes these states as named variables.</p> <h3>Exceptions</h3>
<p>The API methods will all throw a useful exception if an unsuccessful response is received from the API. That is except for &quot;GET&quot; requests that return a 404 response - these will return &quot;undef&quot; for methods that return a value.</p>
<p>If you'd like to catch and handle these exceptions consider using Try::Tiny.</p> <h3>Logging</h3>
<p>This module uses Log::Any and produces some debug messages here and there, but the most useful bits are the info messages produced just before each API call.</p> <h3>Project ID</h3>
<p>Note that many API calls require a $project_id. This can be specified as a numeric project &quot;ID&quot; or, in many cases, maybe all cases, as a &quot;NAMESPACE_PATH/PROJECT_PATH&quot; string. The GitLab documentation on this point is vague.</p> <h2>REQUIRED ARGUMENTS</h2> <h3>url</h3>
<p>The URL to your v4 API endpoint. Typically this will be something like &quot;https://git.example.com/api/v4&quot;.</p> <h2>OPTIONAL ARGUMENTS</h2> <h3>access_token</h3>
<p>A GitLab API OAuth2 token. If set then &quot;private_token&quot; may not be set.</p>
<p>See &lt;https://docs.gitlab.com/ce/api/#oauth2-tokens&gt;.</p> <h3>private_token</h3>
<p>A GitLab API personal token. If set then &quot;access_token&quot; may not be set.</p>
<p>See &lt;https://docs.gitlab.com/ce/api/#personal-access-tokens&gt;.</p> <h3>retries</h3>
<p>The number of times the request should be retried in case it fails (5XX HTTP response code). Defaults to 0 (false), meaning that a failed request will not be retried.</p> <h3>sudo_user</h3>
<p>The user to execute API calls as. You may find it more useful to use the &quot;sudo&quot; method instead.</p>
<p>See &lt;https://docs.gitlab.com/ce/api/#sudo&gt;.</p> <h3>rest_client</h3>
<p>An instance of GitLab::API::v4::RESTClient (or whatever &quot;rest_client_class&quot; is set to). Typically you will not be setting this as it defaults to a new instance and customization should not be necessary.</p> <h3>rest_client_class</h3>
<p>The class to use when constructing the &quot;rest_client&quot;. Defaults to GitLab::API::v4::RESTClient.</p> <h2>UTILITY METHODS</h2> <h3>paginator</h3>
<pre>    my $paginator = $api-&gt;paginator( $method, @method_args );
    
    my $members = $api-&gt;paginator('group_members', $group_id);
    while (my $member = $members-&gt;next()) {
        ...
    }
    
    my $users_pager = $api-&gt;paginator('users');
    while (my $users = $users_pager-&gt;next_page()) {
        ...
    }
    
    my $all_open_issues = $api-&gt;paginator(
        'issues',
        $project_id,
        { state=&gt;'opened' },
    )-&gt;all();
</pre>
<p>Given a method who supports the &quot;page&quot; and &quot;per_page&quot; parameters, and returns an array ref, this will return a GitLab::API::v4::Paginator object that will allow you to walk the records one page or one record at a time.</p> <h3>sudo</h3>
<pre>    $api-&gt;sudo('fred')-&gt;create_issue(...);
</pre>
<p>Returns a new instance of GitLab::API::v4 with the &quot;sudo_user&quot; argument set.</p>
<p>See &lt;https://docs.gitlab.com/ce/api/#sudo&gt;.</p> <h2>API METHODS</h2> <h3>Award Emoji</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/award_emoji.html&gt;.</p>
<dl> 
<dt>issue_award_emojis</dt> 
<dd> <pre>    my $award_emojis = $api-&gt;issue_award_emojis(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_award_emojis</dt> 
<dd> <pre>    my $award_emojis = $api-&gt;merge_request_award_emojis(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>snippet_award_emojis</dt> 
<dd> <pre>    my $award_emojis = $api-&gt;snippet_award_emojis(
        $project_id,
        $merge_request_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_id/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>issue_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;issue_award_emoji(
        $project_id,
        $issue_iid,
        $award_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;merge_request_award_emoji(
        $project_id,
        $merge_request_iid,
        $award_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd> 
<dt>snippet_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;snippet_award_emoji(
        $project_id,
        $snippet_id,
        $award_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/snippets/:snippet_id/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_issue_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;create_issue_award_emoji(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>create_merge_request_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;create_merge_request_award_emoji(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>create_snippet_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;create_snippet_award_emoji(
        $project_id,
        $snippet_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/snippets/:snippet_id/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_issue_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;delete_issue_award_emoji(
        $project_id,
        $issue_id,
        $award_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/issues/:issue_id/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_merge_request_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;delete_merge_request_award_emoji(
        $project_id,
        $merge_request_id,
        $award_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_id/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_snippet_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;delete_snippet_award_emoji(
        $project_id,
        $snippet_id,
        $award_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/snippets/:snippet_id/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd> 
<dt>issue_note_award_emojis</dt> 
<dd> <pre>    my $award_emojis = $api-&gt;issue_note_award_emojis(
        $project_id,
        $issue_iid,
        $note_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/notes/:note_id/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>issue_note_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;issue_note_award_emoji(
        $project_id,
        $issue_iid,
        $note_id,
        $award_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/notes/:note_id/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_issue_note_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;create_issue_note_award_emoji(
        $project_id,
        $issue_iid,
        $note_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/notes/:note_id/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_issue_note_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;delete_issue_note_award_emoji(
        $project_id,
        $issue_iid,
        $note_id,
        $award_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/issues/:issue_iid/notes/:note_id/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_note_award_emojis</dt> 
<dd> <pre>    my $award_emojis = $api-&gt;merge_request_note_award_emojis(
        $project_id,
        $merge_request_iid,
        $note_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/notes/:note_id/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_note_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;merge_request_note_award_emoji(
        $project_id,
        $merge_request_iid,
        $note_id,
        $award_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/notes/:note_id/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_merge_request_note_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;create_merge_request_note_award_emoji(
        $project_id,
        $merge_request_iid,
        $note_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/notes/:note_id/award_emoji&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_merge_request_note_award_emoji</dt> 
<dd> <pre>    my $award_emoji = $api-&gt;delete_merge_request_note_award_emoji(
        $project_id,
        $merge_request_iid,
        $note_id,
        $award_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/notes/:note_id/award_emoji/:award_id&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Branches</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/branches.html&gt;.</p>
<dl> 
<dt>branches</dt> 
<dd> <pre>    my $branches = $api-&gt;branches(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/branches&quot; and returns the decoded response content.</p> </dd> 
<dt>branch</dt> 
<dd> <pre>    my $branch = $api-&gt;branch(
        $project_id,
        $branch_name,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/branches/:branch_name&quot; and returns the decoded response content.</p> </dd> 
<dt>create_branch</dt> 
<dd> <pre>    my $branch = $api-&gt;create_branch(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/repository/branches&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_branch</dt> 
<dd> <pre>    $api-&gt;delete_branch(
        $project_id,
        $branch_name,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/repository/branches/:branch_name&quot;.</p> </dd> 
<dt>delete_merged_branches</dt> 
<dd> <pre>    $api-&gt;delete_merged_branches(
        $project_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/repository/merged_branches&quot;.</p> </dd>
</dl> <h3>Broadcast Messages</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/broadcast_messages.html&gt;.</p>
<dl> 
<dt>broadcast_messages</dt> 
<dd> <pre>    my $messages = $api-&gt;broadcast_messages(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;broadcast_messages&quot; and returns the decoded response content.</p> </dd> 
<dt>broadcast_message</dt> 
<dd> <pre>    my $message = $api-&gt;broadcast_message(
        $message_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;broadcast_messages/:message_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_broadcast_message</dt> 
<dd> <pre>    my $message = $api-&gt;create_broadcast_message(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;broadcast_messages&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_broadcast_message</dt> 
<dd> <pre>    my $message = $api-&gt;edit_broadcast_message(
        $message_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;broadcast_messages/:message_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_broadcast_message</dt> 
<dd> <pre>    $api-&gt;delete_broadcast_message(
        $message_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;broadcast_messages/:message_id&quot;.</p> </dd>
</dl> <h3>Project-level Variables</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/project_level_variables.html&gt;.</p>
<dl> 
<dt>project_variables</dt> 
<dd> <pre>    my $variables = $api-&gt;project_variables(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/variables&quot; and returns the decoded response content.</p> </dd> 
<dt>project_variable</dt> 
<dd> <pre>    my $variable = $api-&gt;project_variable(
        $project_id,
        $variable_key,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/variables/:variable_key&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project_variable</dt> 
<dd> <pre>    my $variable = $api-&gt;create_project_variable(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/variables&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_project_variable</dt> 
<dd> <pre>    my $variable = $api-&gt;edit_project_variable(
        $project_id,
        $variable_key,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/variables/:variable_key&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_project_variable</dt> 
<dd> <pre>    $api-&gt;delete_project_variable(
        $project_id,
        $variable_key,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/variables/:variable_key&quot;.</p> </dd>
</dl> <h3>Group-level Variables</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/group_level_variables.html&gt;.</p>
<dl> 
<dt>group_variables</dt> 
<dd> <pre>    my $variables = $api-&gt;group_variables(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/variables&quot; and returns the decoded response content.</p> </dd> 
<dt>group_variable</dt> 
<dd> <pre>    my $variable = $api-&gt;group_variable(
        $group_id,
        $variable_key,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/variables/:variable_key&quot; and returns the decoded response content.</p> </dd> 
<dt>create_group_variable</dt> 
<dd> <pre>    my $variable = $api-&gt;create_group_variable(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/variables&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_group_variable</dt> 
<dd> <pre>    my $variable = $api-&gt;edit_group_variable(
        $group_id,
        $variable_key,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;groups/:group_id/variables/:variable_key&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_group_variable</dt> 
<dd> <pre>    $api-&gt;delete_group_variable(
        $group_id,
        $variable_key,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id/variables/:variable_key&quot;.</p> </dd>
</dl> <h3>Snippets</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/snippets.html&gt;.</p>
<dl> 
<dt>snippets</dt> 
<dd> <pre>    my $snippets = $api-&gt;snippets();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;snippets&quot; and returns the decoded response content.</p> </dd> 
<dt>snippet</dt> 
<dd> <pre>    my $snippet = $api-&gt;snippet(
        $snippet_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;snippets/:snippet_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_snippet</dt> 
<dd> <pre>    my $snippet = $api-&gt;create_snippet(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;snippets&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_snippet</dt> 
<dd> <pre>    my $snippet = $api-&gt;edit_snippet(
        $snippet_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;snippets/:snippet_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_snippet</dt> 
<dd> <pre>    $api-&gt;delete_snippet(
        $snippet_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;snippets/:snippet_id&quot;.</p> </dd> 
<dt>public_snippets</dt> 
<dd> <pre>    my $snippets = $api-&gt;public_snippets(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;snippets/public&quot; and returns the decoded response content.</p> </dd> 
<dt>snippet_user_agent_detail</dt> 
<dd> <pre>    my $user_agent = $api-&gt;snippet_user_agent_detail(
        $snippet_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;snippets/:snippet_id/user_agent_detail&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Commits</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/commits.html&gt;.</p>
<dl> 
<dt>commits</dt> 
<dd> <pre>    my $commits = $api-&gt;commits(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/commits&quot; and returns the decoded response content.</p> </dd> 
<dt>create_commit</dt> 
<dd> <pre>    my $commit = $api-&gt;create_commit(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/repository/commits&quot; and returns the decoded response content.</p> </dd> 
<dt>commit</dt> 
<dd> <pre>    my $commit = $api-&gt;commit(
        $project_id,
        $commit_sha,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/commits/:commit_sha&quot; and returns the decoded response content.</p> </dd> 
<dt>commit_refs</dt> 
<dd> <pre>    my $refs = $api-&gt;commit_refs(
        $project_id,
        $commit_sha,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/commits/:commit_sha/refs&quot; and returns the decoded response content.</p> </dd> 
<dt>cherry_pick_commit</dt> 
<dd> <pre>    my $commit = $api-&gt;cherry_pick_commit(
        $project_id,
        $commit_sha,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/repository/commits/:commit_sha/cherry_pick&quot; and returns the decoded response content.</p> </dd> 
<dt>commit_diff</dt> 
<dd> <pre>    my $diff = $api-&gt;commit_diff(
        $project_id,
        $commit_sha,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/commits/:commit_sha/diff&quot; and returns the decoded response content.</p> </dd> 
<dt>commit_comments</dt> 
<dd> <pre>    my $comments = $api-&gt;commit_comments(
        $project_id,
        $commit_sha,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/commits/:commit_sha/comments&quot; and returns the decoded response content.</p> </dd> 
<dt>create_commit_comment</dt> 
<dd> <pre>    $api-&gt;create_commit_comment(
        $project_id,
        $commit_sha,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/repository/commits/:commit_sha/comments&quot;.</p> </dd> 
<dt>commit_statuses</dt> 
<dd> <pre>    my $build_statuses = $api-&gt;commit_statuses(
        $project_id,
        $commit_sha,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/commits/:commit_sha/statuses&quot; and returns the decoded response content.</p> </dd> 
<dt>create_commit_status</dt> 
<dd> <pre>    my $build_status = $api-&gt;create_commit_status(
        $project_id,
        $commit_sha,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/statuses/:commit_sha&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Container Registry</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/container_registry.html&gt;.</p>
<dl> 
<dt>registry_repositories_in_project</dt> 
<dd> <pre>    my $registry_repositories = $api-&gt;registry_repositories_in_project(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/registry/repositories&quot; and returns the decoded response content.</p> </dd> 
<dt>registry_repositories_in_group</dt> 
<dd> <pre>    my $registry_repositories = $api-&gt;registry_repositories_in_group(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/registry/repositories&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_registry_repository</dt> 
<dd> <pre>    $api-&gt;delete_registry_repository(
        $project_id,
        $repository_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/registry/repositories/:repository_id&quot;.</p> </dd> 
<dt>registry_repository_tags</dt> 
<dd> <pre>    my $tags = $api-&gt;registry_repository_tags(
        $project_id,
        $repository_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/registry/repositories/:repository_id/tags&quot; and returns the decoded response content.</p> </dd> 
<dt>registry_repository_tag</dt> 
<dd> <pre>    my $tag = $api-&gt;registry_repository_tag(
        $project_id,
        $repository_id,
        $tag_name,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/registry/repositories/:repository_id/tags/:tag_name&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_registry_repository_tag</dt> 
<dd> <pre>    $api-&gt;delete_registry_repository_tag(
        $project_id,
        $repository_id,
        $tag_name,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/registry/repositories/:repository_id/tags/:tag_name&quot;.</p> </dd> 
<dt>bulk_delete_registry_repository_tags</dt> 
<dd> <pre>    $api-&gt;bulk_delete_registry_repository_tags(
        $project_id,
        $repository_id,
        \%params,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/registry/repositories/:repository_id/tags&quot;.</p> </dd>
</dl> <h3>Custom Attributes</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/custom_attributes.html&gt;.</p>
<dl> 
<dt>custom_user_attributes</dt> 
<dd> <pre>    my $attributes = $api-&gt;custom_user_attributes(
        $user_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/custom_attributes&quot; and returns the decoded response content.</p> </dd> 
<dt>custom_group_attributes</dt> 
<dd> <pre>    my $attributes = $api-&gt;custom_group_attributes(
        $group_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/custom_attributes&quot; and returns the decoded response content.</p> </dd> 
<dt>custom_project_attributes</dt> 
<dd> <pre>    my $attributes = $api-&gt;custom_project_attributes(
        $project_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/custom_attributes&quot; and returns the decoded response content.</p> </dd> 
<dt>custom_user_attribute</dt> 
<dd> <pre>    my $attribute = $api-&gt;custom_user_attribute(
        $user_id,
        $attribute_key,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/custom_attributes/:attribute_key&quot; and returns the decoded response content.</p> </dd> 
<dt>custom_group_attribute</dt> 
<dd> <pre>    my $attribute = $api-&gt;custom_group_attribute(
        $group_id,
        $attribute_key,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/custom_attributes/:attribute_key&quot; and returns the decoded response content.</p> </dd> 
<dt>custom_project_attribute</dt> 
<dd> <pre>    my $attribute = $api-&gt;custom_project_attribute(
        $project_id,
        $attribute_key,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/custom_attributes/:attribute_key&quot; and returns the decoded response content.</p> </dd> 
<dt>set_custom_user_attribute</dt> 
<dd> <pre>    my $attribute = $api-&gt;set_custom_user_attribute(
        $user_id,
        $attribute_key,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;users/:user_id/custom_attributes/:attribute_key&quot; and returns the decoded response content.</p> </dd> 
<dt>set_custom_group_attribute</dt> 
<dd> <pre>    my $attribute = $api-&gt;set_custom_group_attribute(
        $group_id,
        $attribute_key,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;groups/:group_id/custom_attributes/:attribute_key&quot; and returns the decoded response content.</p> </dd> 
<dt>set_custom_project_attribute</dt> 
<dd> <pre>    my $attribute = $api-&gt;set_custom_project_attribute(
        $project_id,
        $attribute_key,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/custom_attributes/:attribute_key&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_custom_user_attribute</dt> 
<dd> <pre>    $api-&gt;delete_custom_user_attribute(
        $user_id,
        $attribute_key,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;users/:user_id/custom_attributes/:attribute_key&quot;.</p> </dd> 
<dt>delete_custom_group_attribute</dt> 
<dd> <pre>    $api-&gt;delete_custom_group_attribute(
        $group_id,
        $attribute_key,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id/custom_attributes/:attribute_key&quot;.</p> </dd> 
<dt>delete_custom_project_attribute</dt> 
<dd> <pre>    $api-&gt;delete_custom_project_attribute(
        $project_id,
        $attribute_key,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/custom_attributes/:attribute_key&quot;.</p> </dd>
</dl> <h3>Deployments</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/deployments.html&gt;.</p>
<dl> 
<dt>deployments</dt> 
<dd> <pre>    my $deployments = $api-&gt;deployments(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/deployments&quot; and returns the decoded response content.</p> </dd> 
<dt>deployment</dt> 
<dd> <pre>    my $deployment = $api-&gt;deployment(
        $project_id,
        $deployment_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/deployments/:deployment_id&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Deploy Keys</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/deploy_keys.html&gt;.</p>
<dl> 
<dt>all_deploy_keys</dt> 
<dd> <pre>    my $keys = $api-&gt;all_deploy_keys(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;deploy_keys&quot; and returns the decoded response content.</p> </dd> 
<dt>deploy_keys</dt> 
<dd> <pre>    my $keys = $api-&gt;deploy_keys(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/deploy_keys&quot; and returns the decoded response content.</p> </dd> 
<dt>deploy_key</dt> 
<dd> <pre>    my $key = $api-&gt;deploy_key(
        $project_id,
        $key_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/deploy_keys/:key_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_deploy_key</dt> 
<dd> <pre>    my $key = $api-&gt;create_deploy_key(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/deploy_keys&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_deploy_key</dt> 
<dd> <pre>    $api-&gt;delete_deploy_key(
        $project_id,
        $key_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/deploy_keys/:key_id&quot;.</p> </dd> 
<dt>enable_deploy_key</dt> 
<dd> <pre>    my $key = $api-&gt;enable_deploy_key(
        $project_id,
        $key_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/deploy_keys/:key_id/enable&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Environments</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/environments.html&gt;.</p>
<dl> 
<dt>environments</dt> 
<dd> <pre>    my $environments = $api-&gt;environments(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/environments&quot; and returns the decoded response content.</p> </dd> 
<dt>create_environment</dt> 
<dd> <pre>    my $environment = $api-&gt;create_environment(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/environments&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_environment</dt> 
<dd> <pre>    my $environment = $api-&gt;edit_environment(
        $project_id,
        $environments_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/environments/:environments_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_environment</dt> 
<dd> <pre>    $api-&gt;delete_environment(
        $project_id,
        $environment_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/environments/:environment_id&quot;.</p> </dd> 
<dt>stop_environment</dt> 
<dd> <pre>    my $environment = $api-&gt;stop_environment(
        $project_id,
        $environment_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/environments/:environment_id/stop&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Events</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/events.html&gt;.</p>
<dl> 
<dt>all_events</dt> 
<dd> <pre>    my $events = $api-&gt;all_events(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;events&quot; and returns the decoded response content.</p> </dd> 
<dt>user_events</dt> 
<dd> <pre>    my $events = $api-&gt;user_events(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/events&quot; and returns the decoded response content.</p> </dd> 
<dt>project_events</dt> 
<dd> <pre>    my $events = $api-&gt;project_events(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/events&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Feature flags</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/features.html&gt;.</p>
<dl> 
<dt>features</dt> 
<dd> <pre>    my $features = $api-&gt;features();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;features&quot; and returns the decoded response content.</p> </dd> 
<dt>set_feature</dt> 
<dd> <pre>    my $feature = $api-&gt;set_feature(
        $name,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;features/:name&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Gitignores</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/templates/gitignores.html&gt;.</p>
<dl> 
<dt>gitignores_templates</dt> 
<dd> <pre>    my $templates = $api-&gt;gitignores_templates(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;templates/gitignores&quot; and returns the decoded response content.</p> </dd> 
<dt>gitignores_template</dt> 
<dd> <pre>    my $template = $api-&gt;gitignores_template(
        $template_key,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;templates/gitignores/:template_key&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>GitLab CI YMLs</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/templates/gitlab_ci_ymls.html&gt;.</p>
<dl> 
<dt>gitlab_ci_ymls_templates</dt> 
<dd> <pre>    my $templates = $api-&gt;gitlab_ci_ymls_templates(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;templates/gitlab_ci_ymls&quot; and returns the decoded response content.</p> </dd> 
<dt>gitlab_ci_ymls_template</dt> 
<dd> <pre>    my $template = $api-&gt;gitlab_ci_ymls_template(
        $template_key,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;templates/gitlab_ci_ymls/:template_key&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Groups</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/groups.html&gt;.</p>
<dl> 
<dt>groups</dt> 
<dd> <pre>    my $groups = $api-&gt;groups(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups&quot; and returns the decoded response content.</p> </dd> 
<dt>group_subgroups</dt> 
<dd> <pre>    my $subgroups = $api-&gt;group_subgroups(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/subgroups&quot; and returns the decoded response content.</p> </dd> 
<dt>group_projects</dt> 
<dd> <pre>    my $projects = $api-&gt;group_projects(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/projects&quot; and returns the decoded response content.</p> </dd> 
<dt>group</dt> 
<dd> <pre>    my $group = $api-&gt;group(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_group</dt> 
<dd> <pre>    $api-&gt;create_group(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups&quot;.</p> </dd> 
<dt>transfer_project_to_group</dt> 
<dd> <pre>    $api-&gt;transfer_project_to_group(
        $group_id,
        $project_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/projects/:project_id&quot;.</p> </dd> 
<dt>edit_group</dt> 
<dd> <pre>    my $group = $api-&gt;edit_group(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;groups/:group_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_group</dt> 
<dd> <pre>    $api-&gt;delete_group(
        $group_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id&quot;.</p> </dd> 
<dt>sync_group_with_ldap</dt> 
<dd> <pre>    $api-&gt;sync_group_with_ldap(
        $group_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/ldap_sync&quot;.</p> </dd> 
<dt>create_ldap_group_link</dt> 
<dd> <pre>    $api-&gt;create_ldap_group_link(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/ldap_group_links&quot;.</p> </dd> 
<dt>delete_ldap_group_link</dt> 
<dd> <pre>    $api-&gt;delete_ldap_group_link(
        $group_id,
        $cn,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id/ldap_group_links/:cn&quot;.</p> </dd> 
<dt>delete_ldap_provider_group_link</dt> 
<dd> <pre>    $api-&gt;delete_ldap_provider_group_link(
        $group_id,
        $provider,
        $cn,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id/ldap_group_links/:provider/:cn&quot;.</p> </dd> 
<dt>share_group_with_group</dt> 
<dd> <pre>    $api-&gt;share_group_with_group(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/share&quot;.</p> </dd> 
<dt>unshare_group_with_group</dt> 
<dd> <pre>    $api-&gt;unshare_group_with_group(
        $group_id,
        $shared_with_group_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id/share/:shared_with_group_id&quot;.</p> </dd>
</dl> <h3>Group access requests</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/access_requests.html&gt;.</p>
<dl> 
<dt>group_access_requests</dt> 
<dd> <pre>    my $requests = $api-&gt;group_access_requests(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/access_requests&quot; and returns the decoded response content.</p> </dd> 
<dt>request_group_access</dt> 
<dd> <pre>    my $request = $api-&gt;request_group_access(
        $group_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/access_requests&quot; and returns the decoded response content.</p> </dd> 
<dt>approve_group_access</dt> 
<dd> <pre>    my $request = $api-&gt;approve_group_access(
        $group_id,
        $user_id,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;groups/:group_id/access_requests/:user_id/approve&quot; and returns the decoded response content.</p> </dd> 
<dt>deny_group_access</dt> 
<dd> <pre>    $api-&gt;deny_group_access(
        $group_id,
        $user_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id/access_requests/:user_id&quot;.</p> </dd>
</dl> <h3>Group badges</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/group_badges.html&gt;.</p>
<dl> 
<dt>group_badges</dt> 
<dd> <pre>    my $badges = $api-&gt;group_badges(
        $group_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/badges&quot; and returns the decoded response content.</p> </dd> 
<dt>group_badge</dt> 
<dd> <pre>    my $badge = $api-&gt;group_badge(
        $group_id,
        $badge_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/badges/:badge_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_group_badge</dt> 
<dd> <pre>    my $badge = $api-&gt;create_group_badge(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/badges&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_group_badge</dt> 
<dd> <pre>    my $badge = $api-&gt;edit_group_badge(
        $group_id,
        $badge_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;groups/:group_id/badges/:badge_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_group_badge</dt> 
<dd> <pre>    $api-&gt;delete_group_badge(
        $group_id,
        $badge_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id/badges/:badge_id&quot;.</p> </dd> 
<dt>preview_group_badge</dt> 
<dd> <pre>    my $preview = $api-&gt;preview_group_badge(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/badges/render&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Group members</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/members.html&gt;.</p>
<dl> 
<dt>group_members</dt> 
<dd> <pre>    my $members = $api-&gt;group_members(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/members&quot; and returns the decoded response content.</p> </dd> 
<dt>all_group_members</dt> 
<dd> <pre>    my $members = $api-&gt;all_group_members(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/members/all&quot; and returns the decoded response content.</p> </dd> 
<dt>group_member</dt> 
<dd> <pre>    my $member = $api-&gt;group_member(
        $project_id,
        $user_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:project_id/members/:user_id&quot; and returns the decoded response content.</p> </dd> 
<dt>add_group_member</dt> 
<dd> <pre>    my $member = $api-&gt;add_group_member(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/members&quot; and returns the decoded response content.</p> </dd> 
<dt>update_group_member</dt> 
<dd> <pre>    my $member = $api-&gt;update_group_member(
        $group_id,
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;groups/:group_id/members/:user_id&quot; and returns the decoded response content.</p> </dd> 
<dt>remove_group_member</dt> 
<dd> <pre>    $api-&gt;remove_group_member(
        $group_id,
        $user_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id/members/:user_id&quot;.</p> </dd>
</dl> <h3>Issues</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/issues.html&gt;.</p>
<dl> 
<dt>global_issues</dt> 
<dd> <pre>    my $issues = $api-&gt;global_issues(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;issues&quot; and returns the decoded response content.</p> </dd> 
<dt>group_issues</dt> 
<dd> <pre>    my $issues = $api-&gt;group_issues(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/issues&quot; and returns the decoded response content.</p> </dd> 
<dt>issues</dt> 
<dd> <pre>    my $issues = $api-&gt;issues(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues&quot; and returns the decoded response content.</p> </dd> 
<dt>issue</dt> 
<dd> <pre>    my $issue = $api-&gt;issue(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid&quot; and returns the decoded response content.</p> </dd> 
<dt>create_issue</dt> 
<dd> <pre>    my $issue = $api-&gt;create_issue(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_issue</dt> 
<dd> <pre>    my $issue = $api-&gt;edit_issue(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/issues/:issue_iid&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_issue</dt> 
<dd> <pre>    $api-&gt;delete_issue(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/issues/:issue_iid&quot;.</p> </dd> 
<dt>move_issue</dt> 
<dd> <pre>    my $issue = $api-&gt;move_issue(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/move&quot; and returns the decoded response content.</p> </dd> 
<dt>subscribe_to_issue</dt> 
<dd> <pre>    my $issue = $api-&gt;subscribe_to_issue(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/subscribe&quot; and returns the decoded response content.</p> </dd> 
<dt>unsubscribe_from_issue</dt> 
<dd> <pre>    my $issue = $api-&gt;unsubscribe_from_issue(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/unsubscribe&quot; and returns the decoded response content.</p> </dd> 
<dt>create_issue_todo</dt> 
<dd> <pre>    my $todo = $api-&gt;create_issue_todo(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/todo&quot; and returns the decoded response content.</p> </dd> 
<dt>set_issue_time_estimate</dt> 
<dd> <pre>    my $tracking = $api-&gt;set_issue_time_estimate(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/time_estimate&quot; and returns the decoded response content.</p> </dd> 
<dt>reset_issue_time_estimate</dt> 
<dd> <pre>    my $tracking = $api-&gt;reset_issue_time_estimate(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/reset_time_estimate&quot; and returns the decoded response content.</p> </dd> 
<dt>add_issue_spent_time</dt> 
<dd> <pre>    my $tracking = $api-&gt;add_issue_spent_time(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/add_spent_time&quot; and returns the decoded response content.</p> </dd> 
<dt>reset_issue_spent_time</dt> 
<dd> <pre>    my $tracking = $api-&gt;reset_issue_spent_time(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/reset_spent_time&quot; and returns the decoded response content.</p> </dd> 
<dt>issue_time_stats</dt> 
<dd> <pre>    my $tracking = $api-&gt;issue_time_stats(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/time_stats&quot; and returns the decoded response content.</p> </dd> 
<dt>issue_closed_by</dt> 
<dd> <pre>    my $merge_requests = $api-&gt;issue_closed_by(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/closed_by&quot; and returns the decoded response content.</p> </dd> 
<dt>issue_user_agent_detail</dt> 
<dd> <pre>    my $user_agent = $api-&gt;issue_user_agent_detail(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/user_agent_detail&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Issue Boards</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/boards.html&gt;.</p>
<dl> 
<dt>project_boards</dt> 
<dd> <pre>    my $boards = $api-&gt;project_boards(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/boards&quot; and returns the decoded response content.</p> </dd> 
<dt>project_board_lists</dt> 
<dd> <pre>    my $lists = $api-&gt;project_board_lists(
        $project_id,
        $board_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/boards/:board_id/lists&quot; and returns the decoded response content.</p> </dd> 
<dt>project_board_list</dt> 
<dd> <pre>    my $list = $api-&gt;project_board_list(
        $project_id,
        $board_id,
        $list_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/boards/:board_id/lists/:list_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project_board_list</dt> 
<dd> <pre>    my $list = $api-&gt;create_project_board_list(
        $project_id,
        $board_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/boards/:board_id/lists&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_project_board_list</dt> 
<dd> <pre>    my $list = $api-&gt;edit_project_board_list(
        $project_id,
        $board_id,
        $list_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/boards/:board_id/lists/:list_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_project_board_list</dt> 
<dd> <pre>    $api-&gt;delete_project_board_list(
        $project_id,
        $board_id,
        $list_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/boards/:board_id/lists/:list_id&quot;.</p> </dd>
</dl> <h3>Group Issue Boards</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/group_boards.html&gt;.</p>
<dl> 
<dt>group_boards</dt> 
<dd> <pre>    my $boards = $api-&gt;group_boards(
        $group_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/boards&quot; and returns the decoded response content.</p> </dd> 
<dt>group_board</dt> 
<dd> <pre>    my $board = $api-&gt;group_board(
        $group_id,
        $board_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/boards/:board_id&quot; and returns the decoded response content.</p> </dd> 
<dt>group_board_lists</dt> 
<dd> <pre>    my $lists = $api-&gt;group_board_lists(
        $group_id,
        $board_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/boards/:board_id/lists&quot; and returns the decoded response content.</p> </dd> 
<dt>group_board_list</dt> 
<dd> <pre>    my $list = $api-&gt;group_board_list(
        $group_id,
        $board_id,
        $list_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/boards/:board_id/lists/:list_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_group_board_list</dt> 
<dd> <pre>    my $list = $api-&gt;create_group_board_list(
        $group_id,
        $board_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/boards/:board_id/lists&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_group_board_list</dt> 
<dd> <pre>    my $list = $api-&gt;edit_group_board_list(
        $group_id,
        $board_id,
        $list_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;groups/:group_id/boards/:board_id/lists/:list_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_group_board_list</dt> 
<dd> <pre>    $api-&gt;delete_group_board_list(
        $group_id,
        $board_id,
        $list_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;groups/:group_id/boards/:board_id/lists/:list_id&quot;.</p> </dd>
</dl> <h3>Jobs</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/jobs.html&gt;.</p>
<dl> 
<dt>jobs</dt> 
<dd> <pre>    my $jobs = $api-&gt;jobs(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/jobs&quot; and returns the decoded response content.</p> </dd> 
<dt>pipeline_jobs</dt> 
<dd> <pre>    my $jobs = $api-&gt;pipeline_jobs(
        $project_id,
        $pipeline_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/pipelines/:pipeline_id/jobs&quot; and returns the decoded response content.</p> </dd> 
<dt>job</dt> 
<dd> <pre>    my $job = $api-&gt;job(
        $project_id,
        $job_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/jobs/:job_id&quot; and returns the decoded response content.</p> </dd> 
<dt>job_artifacts</dt> 
<dd> <pre>    my $artifacts = $api-&gt;job_artifacts(
        $project_id,
        $job_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/jobs/:job_id/artifacts&quot; and returns the decoded response content.</p> </dd> 
<dt>job_artifacts_archive</dt> 
<dd> <pre>    my $archive = $api-&gt;job_artifacts_archive(
        $project_id,
        $ref_name,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/jobs/artifacts/:ref_name/download&quot; and returns the decoded response content.</p> </dd> 
<dt>job_artifacts_file</dt> 
<dd> <pre>    my $file = $api-&gt;job_artifacts_file(
        $project_id,
        $job_id,
        $artifact_path,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/jobs/:job_id/artifacts/:artifact_path&quot; and returns the decoded response content.</p> </dd> 
<dt>job_trace_file</dt> 
<dd> <pre>    my $file = $api-&gt;job_trace_file(
        $project_id,
        $job_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/jobs/:job_id/trace&quot; and returns the decoded response content.</p> </dd> 
<dt>cancel_job</dt> 
<dd> <pre>    my $job = $api-&gt;cancel_job(
        $project_id,
        $job_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/jobs/:job_id/cancel&quot; and returns the decoded response content.</p> </dd> 
<dt>retry_job</dt> 
<dd> <pre>    my $job = $api-&gt;retry_job(
        $project_id,
        $job_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/jobs/:job_id/retry&quot; and returns the decoded response content.</p> </dd> 
<dt>erase_job</dt> 
<dd> <pre>    my $job = $api-&gt;erase_job(
        $project_id,
        $job_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/jobs/:job_id/erase&quot; and returns the decoded response content.</p> </dd> 
<dt>keep_job_artifacts</dt> 
<dd> <pre>    my $job = $api-&gt;keep_job_artifacts(
        $project_id,
        $job_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/jobs/:job_id/artifacts/keep&quot; and returns the decoded response content.</p> </dd> 
<dt>play_job</dt> 
<dd> <pre>    my $job = $api-&gt;play_job(
        $project_id,
        $job_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/jobs/:job_id/play&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Keys</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/keys.html&gt;.</p>
<dl> 
<dt>key</dt> 
<dd> <pre>    my $key = $api-&gt;key(
        $key_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;keys/:key_id&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Labels</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/labels.html&gt;.</p>
<dl> 
<dt>labels</dt> 
<dd> <pre>    my $labels = $api-&gt;labels(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/labels&quot; and returns the decoded response content.</p> </dd> 
<dt>create_label</dt> 
<dd> <pre>    my $label = $api-&gt;create_label(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/labels&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_label</dt> 
<dd> <pre>    $api-&gt;delete_label(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/labels&quot;.</p> </dd> 
<dt>edit_label</dt> 
<dd> <pre>    my $label = $api-&gt;edit_label(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/labels&quot; and returns the decoded response content.</p> </dd> 
<dt>subscribe_to_label</dt> 
<dd> <pre>    my $label = $api-&gt;subscribe_to_label(
        $project_id,
        $label_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/labels/:label_id/subscribe&quot; and returns the decoded response content.</p> </dd> 
<dt>unsubscribe_from_label</dt> 
<dd> <pre>    $api-&gt;unsubscribe_from_label(
        $project_id,
        $label_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/labels/:label_id/unsubscribe&quot;.</p> </dd>
</dl> <h3>Markdown</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/markdown.html&gt;.</p>
<dl> 
<dt>markdown</dt> 
<dd> <pre>    my $html = $api-&gt;markdown(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;markdown&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Merge requests</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/merge_requests.html&gt;.</p>
<dl> 
<dt>global_merge_requests</dt> 
<dd> <pre>    my $merge_requests = $api-&gt;global_merge_requests(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;merge_requests&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_requests</dt> 
<dd> <pre>    my $merge_requests = $api-&gt;merge_requests(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request</dt> 
<dd> <pre>    my $merge_request = $api-&gt;merge_request(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_commits</dt> 
<dd> <pre>    my $commits = $api-&gt;merge_request_commits(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/commits&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_with_changes</dt> 
<dd> <pre>    my $merge_request = $api-&gt;merge_request_with_changes(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/changes&quot; and returns the decoded response content.</p> </dd> 
<dt>create_merge_request</dt> 
<dd> <pre>    my $merge_request = $api-&gt;create_merge_request(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_merge_request</dt> 
<dd> <pre>    my $merge_request = $api-&gt;edit_merge_request(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_merge_request</dt> 
<dd> <pre>    $api-&gt;delete_merge_request(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid&quot;.</p> </dd> 
<dt>accept_merge_request</dt> 
<dd> <pre>    my $merge_request = $api-&gt;accept_merge_request(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/merge&quot; and returns the decoded response content.</p> </dd> 
<dt>approve_merge_request</dt> 
<dd> <pre>    my $merge_request = $api-&gt;approve_merge_request(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/approve&quot; and returns the decoded response content.</p> </dd> 
<dt>unapprove_merge_request</dt> 
<dd> <pre>    my $merge_request = $api-&gt;unapprove_merge_request(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/unapprove&quot; and returns the decoded response content.</p> </dd> 
<dt>cancel_merge_when_pipeline_succeeds</dt> 
<dd> <pre>    my $merge_request = $api-&gt;cancel_merge_when_pipeline_succeeds(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/cancel_merge_when_pipeline_succeeds&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_closes_issues</dt> 
<dd> <pre>    my $issues = $api-&gt;merge_request_closes_issues(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/closes_issues&quot; and returns the decoded response content.</p> </dd> 
<dt>subscribe_to_merge_request</dt> 
<dd> <pre>    my $merge_request = $api-&gt;subscribe_to_merge_request(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/subscribe&quot; and returns the decoded response content.</p> </dd> 
<dt>unsubscribe_from_merge_request</dt> 
<dd> <pre>    my $merge_request = $api-&gt;unsubscribe_from_merge_request(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/unsubscribe&quot; and returns the decoded response content.</p> </dd> 
<dt>create_merge_request_todo</dt> 
<dd> <pre>    my $todo = $api-&gt;create_merge_request_todo(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/todo&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_diff_versions</dt> 
<dd> <pre>    my $versions = $api-&gt;merge_request_diff_versions(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/versions&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_diff_version</dt> 
<dd> <pre>    my $version = $api-&gt;merge_request_diff_version(
        $project_id,
        $merge_request_iid,
        $version_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/versions/:version_id&quot; and returns the decoded response content.</p> </dd> 
<dt>set_merge_request_time_estimate</dt> 
<dd> <pre>    my $tracking = $api-&gt;set_merge_request_time_estimate(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/time_estimate&quot; and returns the decoded response content.</p> </dd> 
<dt>reset_merge_request_time_estimate</dt> 
<dd> <pre>    my $tracking = $api-&gt;reset_merge_request_time_estimate(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/reset_time_estimate&quot; and returns the decoded response content.</p> </dd> 
<dt>add_merge_request_spent_time</dt> 
<dd> <pre>    my $tracking = $api-&gt;add_merge_request_spent_time(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/add_spent_time&quot; and returns the decoded response content.</p> </dd> 
<dt>reset_merge_request_spent_time</dt> 
<dd> <pre>    my $tracking = $api-&gt;reset_merge_request_spent_time(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/reset_spent_time&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_time_stats</dt> 
<dd> <pre>    my $tracking = $api-&gt;merge_request_time_stats(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/time_stats&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Milestones</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/milestones.html&gt;.</p>
<dl> 
<dt>project_milestones</dt> 
<dd> <pre>    my $milestones = $api-&gt;project_milestones(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/milestones&quot; and returns the decoded response content.</p> </dd> 
<dt>project_milestone</dt> 
<dd> <pre>    my $milestone = $api-&gt;project_milestone(
        $project_id,
        $milestone_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/milestones/:milestone_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project_milestone</dt> 
<dd> <pre>    my $milestone = $api-&gt;create_project_milestone(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/milestones&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_project_milestone</dt> 
<dd> <pre>    my $milestone = $api-&gt;edit_project_milestone(
        $project_id,
        $milestone_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/milestones/:milestone_id&quot; and returns the decoded response content.</p> </dd> 
<dt>project_milestone_issues</dt> 
<dd> <pre>    my $issues = $api-&gt;project_milestone_issues(
        $project_id,
        $milestone_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/milestones/:milestone_id/issues&quot; and returns the decoded response content.</p> </dd> 
<dt>project_milestone_merge_requests</dt> 
<dd> <pre>    my $merge_requests = $api-&gt;project_milestone_merge_requests(
        $project_id,
        $milestone_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/milestones/:milestone_id/merge_requests&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Group milestones</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/group_milestones.html&gt;.</p>
<dl> 
<dt>group_milestones</dt> 
<dd> <pre>    my $milestones = $api-&gt;group_milestones(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/milestones&quot; and returns the decoded response content.</p> </dd> 
<dt>group_milestone</dt> 
<dd> <pre>    my $milestone = $api-&gt;group_milestone(
        $group_id,
        $milestone_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/milestones/:milestone_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_group_milestone</dt> 
<dd> <pre>    my $milestone = $api-&gt;create_group_milestone(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;groups/:group_id/milestones&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_group_milestone</dt> 
<dd> <pre>    my $milestone = $api-&gt;edit_group_milestone(
        $group_id,
        $milestone_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;groups/:group_id/milestones/:milestone_id&quot; and returns the decoded response content.</p> </dd> 
<dt>group_milestone_issues</dt> 
<dd> <pre>    my $issues = $api-&gt;group_milestone_issues(
        $group_id,
        $milestone_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/milestones/:milestone_id/issues&quot; and returns the decoded response content.</p> </dd> 
<dt>group_milestone_merge_requests</dt> 
<dd> <pre>    my $merge_requests = $api-&gt;group_milestone_merge_requests(
        $group_id,
        $milestone_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/milestones/:milestone_id/merge_requests&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Namespaces</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/namespaces.html&gt;.</p>
<dl> 
<dt>namespaces</dt> 
<dd> <pre>    my $namespaces = $api-&gt;namespaces(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;namespaces&quot; and returns the decoded response content.</p> </dd> 
<dt>namespace</dt> 
<dd> <pre>    my $namespace = $api-&gt;namespace(
        $namespace_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;namespaces/:namespace_id&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Notes</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/notes.html&gt;.</p>
<dl> 
<dt>issue_notes</dt> 
<dd> <pre>    my $notes = $api-&gt;issue_notes(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/notes&quot; and returns the decoded response content.</p> </dd> 
<dt>issue_note</dt> 
<dd> <pre>    my $note = $api-&gt;issue_note(
        $project_id,
        $issue_iid,
        $note_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/notes/:note_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_issue_note</dt> 
<dd> <pre>    my $note = $api-&gt;create_issue_note(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/notes&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_issue_note</dt> 
<dd> <pre>    $api-&gt;edit_issue_note(
        $project_id,
        $issue_iid,
        $note_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/issues/:issue_iid/notes/:note_id&quot;.</p> </dd> 
<dt>delete_issue_note</dt> 
<dd> <pre>    $api-&gt;delete_issue_note(
        $project_id,
        $issue_iid,
        $note_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/issues/:issue_iid/notes/:note_id&quot;.</p> </dd> 
<dt>snippet_notes</dt> 
<dd> <pre>    my $notes = $api-&gt;snippet_notes(
        $project_id,
        $snippet_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/snippets/:snippet_id/notes&quot; and returns the decoded response content.</p> </dd> 
<dt>snippet_note</dt> 
<dd> <pre>    my $note = $api-&gt;snippet_note(
        $project_id,
        $snippet_id,
        $note_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/snippets/:snippet_id/notes/:note_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_snippet_note</dt> 
<dd> <pre>    my $note = $api-&gt;create_snippet_note(
        $project_id,
        $snippet_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/snippets/:snippet_id/notes&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_snippet_note</dt> 
<dd> <pre>    $api-&gt;edit_snippet_note(
        $project_id,
        $snippet_id,
        $note_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/snippets/:snippet_id/notes/:note_id&quot;.</p> </dd> 
<dt>delete_snippet_note</dt> 
<dd> <pre>    $api-&gt;delete_snippet_note(
        $project_id,
        $snippet_id,
        $note_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/snippets/:snippet_id/notes/:note_id&quot;.</p> </dd> 
<dt>merge_request_notes</dt> 
<dd> <pre>    my $notes = $api-&gt;merge_request_notes(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/notes&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_note</dt> 
<dd> <pre>    my $note = $api-&gt;merge_request_note(
        $project_id,
        $merge_request_iid,
        $note_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/notes/:note_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_merge_request_note</dt> 
<dd> <pre>    my $note = $api-&gt;create_merge_request_note(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/notes&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_merge_request_note</dt> 
<dd> <pre>    $api-&gt;edit_merge_request_note(
        $project_id,
        $merge_request_iid,
        $note_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/notes/:note_id&quot;.</p> </dd> 
<dt>delete_merge_request_note</dt> 
<dd> <pre>    $api-&gt;delete_merge_request_note(
        $project_id,
        $merge_request_iid,
        $note_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/notes/:note_id&quot;.</p> </dd>
</dl> <h3>Discussions</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/discussions.html&gt;.</p>
<dl> 
<dt>issue_discussions</dt> 
<dd> <pre>    my $discussions = $api-&gt;issue_discussions(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/discussions&quot; and returns the decoded response content.</p> </dd> 
<dt>issue_discussion</dt> 
<dd> <pre>    my $discussion = $api-&gt;issue_discussion(
        $project_id,
        $issue_iid,
        $discussion_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/discussions/:discussion_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_issue_discussion</dt> 
<dd> <pre>    my $discussion = $api-&gt;create_issue_discussion(
        $project_id,
        $issue_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/discussions&quot; and returns the decoded response content.</p> </dd> 
<dt>create_issue_discussion_note</dt> 
<dd> <pre>    $api-&gt;create_issue_discussion_note(
        $project_id,
        $issue_iid,
        $discussion_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/issues/:issue_iid/discussions/:discussion_id/notes&quot;.</p> </dd> 
<dt>edit_issue_discussion_note</dt> 
<dd> <pre>    $api-&gt;edit_issue_discussion_note(
        $project_id,
        $issue_iid,
        $discussion_id,
        $note_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/issues/:issue_iid/discussions/:discussion_id/notes/:note_id&quot;.</p> </dd> 
<dt>delete_issue_discussion_note</dt> 
<dd> <pre>    $api-&gt;delete_issue_discussion_note(
        $project_id,
        $issue_iid,
        $discussion_id,
        $note_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/issues/:issue_iid/discussions/:discussion_id/notes/:note_id&quot;.</p> </dd> 
<dt>project_snippet_discussions</dt> 
<dd> <pre>    my $discussions = $api-&gt;project_snippet_discussions(
        $project_id,
        $snippet_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/snippets/:snippet_id/discussions&quot; and returns the decoded response content.</p> </dd> 
<dt>project_snippet_discussion</dt> 
<dd> <pre>    my $discussion = $api-&gt;project_snippet_discussion(
        $project_id,
        $snippet_id,
        $discussion_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/snippets/:snippet_id/discussions/:discussion_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project_snippet_discussion</dt> 
<dd> <pre>    my $discussion = $api-&gt;create_project_snippet_discussion(
        $project_id,
        $snippet_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/snippets/:snippet_id/discussions&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project_snippet_discussion_note</dt> 
<dd> <pre>    $api-&gt;create_project_snippet_discussion_note(
        $project_id,
        $snippet_id,
        $discussion_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/snippets/:snippet_id/discussions/:discussion_id/notes&quot;.</p> </dd> 
<dt>edit_project_snippet_discussion_note</dt> 
<dd> <pre>    $api-&gt;edit_project_snippet_discussion_note(
        $project_id,
        $snippet_id,
        $discussion_id,
        $note_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/snippets/:snippet_id/discussions/:discussion_id/notes/:note_id&quot;.</p> </dd> 
<dt>delete_project_snippet_discussion_note</dt> 
<dd> <pre>    $api-&gt;delete_project_snippet_discussion_note(
        $project_id,
        $snippet_id,
        $discussion_id,
        $note_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/snippets/:snippet_id/discussions/:discussion_id/notes/:note_id&quot;.</p> </dd> 
<dt>merge_request_discussions</dt> 
<dd> <pre>    my $discussions = $api-&gt;merge_request_discussions(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/discussions&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_discussion</dt> 
<dd> <pre>    my $discussion = $api-&gt;merge_request_discussion(
        $project_id,
        $merge_request_iid,
        $discussion_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/discussions/:discussion_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_merge_request_discussion</dt> 
<dd> <pre>    my $discussion = $api-&gt;create_merge_request_discussion(
        $project_id,
        $merge_request_iid,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/discussions&quot; and returns the decoded response content.</p> </dd> 
<dt>resolve_merge_request_discussion</dt> 
<dd> <pre>    $api-&gt;resolve_merge_request_discussion(
        $project_id,
        $merge_request_iid,
        $discussion_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/discussions/:discussion_id&quot;.</p> </dd> 
<dt>create_merge_request_discussion_note</dt> 
<dd> <pre>    $api-&gt;create_merge_request_discussion_note(
        $project_id,
        $merge_request_iid,
        $discussion_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/discussions/:discussion_id/notes&quot;.</p> </dd> 
<dt>edit_merge_request_discussion_note</dt> 
<dd> <pre>    $api-&gt;edit_merge_request_discussion_note(
        $project_id,
        $merge_request_iid,
        $discussion_id,
        $note_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/discussions/:discussion_id/notes/:note_id&quot;.</p> </dd> 
<dt>delete_merge_request_discussion_note</dt> 
<dd> <pre>    $api-&gt;delete_merge_request_discussion_note(
        $project_id,
        $merge_request_iid,
        $discussion_id,
        $note_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/discussions/:discussion_id/notes/:note_id&quot;.</p> </dd> 
<dt>commit_discussions</dt> 
<dd> <pre>    my $discussions = $api-&gt;commit_discussions(
        $project_id,
        $commit_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/commits/:commit_id/discussions&quot; and returns the decoded response content.</p> </dd> 
<dt>commit_discussion</dt> 
<dd> <pre>    my $discussion = $api-&gt;commit_discussion(
        $project_id,
        $commit_id,
        $discussion_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/commits/:commit_id/discussions/:discussion_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_commit_discussion</dt> 
<dd> <pre>    my $discussion = $api-&gt;create_commit_discussion(
        $project_id,
        $commit_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/commits/:commit_id/discussions&quot; and returns the decoded response content.</p> </dd> 
<dt>create_commit_discussion_note</dt> 
<dd> <pre>    $api-&gt;create_commit_discussion_note(
        $project_id,
        $commit_id,
        $discussion_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/commits/:commit_id/discussions/:discussion_id/notes&quot;.</p> </dd> 
<dt>edit_commit_discussion_note</dt> 
<dd> <pre>    $api-&gt;edit_commit_discussion_note(
        $project_id,
        $commit_id,
        $discussion_id,
        $note_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/commits/:commit_id/discussions/:discussion_id/notes/:note_id&quot;.</p> </dd> 
<dt>delete_commit_discussion_note</dt> 
<dd> <pre>    $api-&gt;delete_commit_discussion_note(
        $project_id,
        $commit_id,
        $discussion_id,
        $note_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/commits/:commit_id/discussions/:discussion_id/notes/:note_id&quot;.</p> </dd>
</dl> <h3>Resource label events</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/resource_label_events.html&gt;.</p>
<dl> 
<dt>issue_resource_label_events</dt> 
<dd> <pre>    my $events = $api-&gt;issue_resource_label_events(
        $project_id,
        $issue_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/resource_label_events&quot; and returns the decoded response content.</p> </dd> 
<dt>issue_resource_label_event</dt> 
<dd> <pre>    my $event = $api-&gt;issue_resource_label_event(
        $project_id,
        $issue_iid,
        $resource_label_event_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/issues/:issue_iid/resource_label_events/:resource_label_event_id&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_resource_label_events</dt> 
<dd> <pre>    my $events = $api-&gt;merge_request_resource_label_events(
        $project_id,
        $merge_request_iid,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/resource_label_events&quot; and returns the decoded response content.</p> </dd> 
<dt>merge_request_resource_label_event</dt> 
<dd> <pre>    my $event = $api-&gt;merge_request_resource_label_event(
        $project_id,
        $merge_request_iid,
        $resource_label_event_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/merge_requests/:merge_request_iid/resource_label_events/:resource_label_event_id&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Notification settings</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/notification_settings.html&gt;.</p>
<dl> 
<dt>global_notification_settings</dt> 
<dd> <pre>    my $settings = $api-&gt;global_notification_settings();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;notification_settings&quot; and returns the decoded response content.</p> </dd> 
<dt>set_global_notification_settings</dt> 
<dd> <pre>    my $settings = $api-&gt;set_global_notification_settings(
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;notification_settings&quot; and returns the decoded response content.</p> </dd> 
<dt>group_notification_settings</dt> 
<dd> <pre>    my $settings = $api-&gt;group_notification_settings(
        $group_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;groups/:group_id/notification_settings&quot; and returns the decoded response content.</p> </dd> 
<dt>project_notification_settings</dt> 
<dd> <pre>    my $settings = $api-&gt;project_notification_settings(
        $project_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/notification_settings&quot; and returns the decoded response content.</p> </dd> 
<dt>set_group_notification_settings</dt> 
<dd> <pre>    my $settings = $api-&gt;set_group_notification_settings(
        $group_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;groups/:group_id/notification_settings&quot; and returns the decoded response content.</p> </dd> 
<dt>set_project_notification_settings</dt> 
<dd> <pre>    my $settings = $api-&gt;set_project_notification_settings(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/notification_settings&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Licenses</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/templates/licenses.html&gt;.</p>
<dl> 
<dt>license_templates</dt> 
<dd> <pre>    my $templates = $api-&gt;license_templates(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;templates/licenses&quot; and returns the decoded response content.</p> </dd> 
<dt>license_template</dt> 
<dd> <pre>    my $template = $api-&gt;license_template(
        $template_key,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;templates/licenses/:template_key&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Pages domains</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/pages_domains.html&gt;.</p>
<dl> 
<dt>global_pages_domains</dt> 
<dd> <pre>    my $domains = $api-&gt;global_pages_domains(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;pages/domains&quot; and returns the decoded response content.</p> </dd> 
<dt>pages_domains</dt> 
<dd> <pre>    my $domains = $api-&gt;pages_domains(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/pages/domains&quot; and returns the decoded response content.</p> </dd> 
<dt>pages_domain</dt> 
<dd> <pre>    my $domain = $api-&gt;pages_domain(
        $project_id,
        $domain,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/pages/domains/:domain&quot; and returns the decoded response content.</p> </dd> 
<dt>create_pages_domain</dt> 
<dd> <pre>    my $domain = $api-&gt;create_pages_domain(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/pages/domains&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_pages_domain</dt> 
<dd> <pre>    my $domain = $api-&gt;edit_pages_domain(
        $project_id,
        $domain,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/pages/domains/:domain&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_pages_domain</dt> 
<dd> <pre>    $api-&gt;delete_pages_domain(
        $project_id,
        $domain,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/pages/domains/:domain&quot;.</p> </dd>
</dl> <h3>Pipelines</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/pipelines.html&gt;.</p>
<dl> 
<dt>pipelines</dt> 
<dd> <pre>    my $pipelines = $api-&gt;pipelines(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/pipelines&quot; and returns the decoded response content.</p> </dd> 
<dt>pipeline</dt> 
<dd> <pre>    my $pipeline = $api-&gt;pipeline(
        $project_id,
        $pipeline_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/pipelines/:pipeline_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_pipeline</dt> 
<dd> <pre>    my $pipeline = $api-&gt;create_pipeline(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/pipeline&quot; and returns the decoded response content.</p> <p>Git ref (branch or tag) name must be specified in the &quot;ref&quot; field of the %params hash. It's also possible to pass variables to a pipeline in the &quot;variables&quot; field like in the following example:</p>  <pre>    my $pipeline = $api-&gt;create_pipeline(
        $project_id,
        {
            'ref'     =&gt; 'master',
            variables =&gt; [
                { 'key' =&gt; 'VARIABLE1', 'value' =&gt; 'VALUE1' },
                { 'key' =&gt; 'VARIABLE2', 'value' =&gt; 'VALUE2' },
            ],
        },
    );
    </pre> </dd> 
<dt>retry_pipeline_jobs</dt> 
<dd> <pre>    my $pipeline = $api-&gt;retry_pipeline_jobs(
        $project_id,
        $pipeline_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/pipelines/:pipeline_id/retry&quot; and returns the decoded response content.</p> </dd> 
<dt>cancel_pipeline_jobs</dt> 
<dd> <pre>    my $pipeline = $api-&gt;cancel_pipeline_jobs(
        $project_id,
        $pipeline_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/pipelines/:pipeline_id/cancel&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_pipeline</dt> 
<dd> <pre>    $api-&gt;delete_pipeline(
        $project_id,
        $pipeline_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/pipelines/:pipeline_id&quot;.</p> </dd>
</dl> <h3>Pipeline triggers</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/pipeline_triggers.html&gt;.</p>
<dl> 
<dt>triggers</dt> 
<dd> <pre>    my $triggers = $api-&gt;triggers(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/triggers&quot; and returns the decoded response content.</p> </dd> 
<dt>trigger</dt> 
<dd> <pre>    my $trigger = $api-&gt;trigger(
        $project_id,
        $trigger_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/triggers/:trigger_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_trigger</dt> 
<dd> <pre>    my $trigger = $api-&gt;create_trigger(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/triggers&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_trigger</dt> 
<dd> <pre>    my $trigger = $api-&gt;edit_trigger(
        $project_id,
        $trigger_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/triggers/:trigger_id&quot; and returns the decoded response content.</p> </dd> 
<dt>take_ownership_of_trigger</dt> 
<dd> <pre>    my $trigger = $api-&gt;take_ownership_of_trigger(
        $project_id,
        $trigger_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/triggers/:trigger_id/take_ownership&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_trigger</dt> 
<dd> <pre>    $api-&gt;delete_trigger(
        $project_id,
        $trigger_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/triggers/:trigger_id&quot;.</p> </dd> 
<dt>trigger_pipeline</dt> 
<dd> <pre>    my $pipeline = $api-&gt;trigger_pipeline(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/trigger/pipeline&quot; and returns the decoded response content.</p> <p>The API authentication token (&quot;private_token&quot; or &quot;access_token&quot; parameters in a constructor) is not needed when using this method, however You must pass trigger token (generated at the trigger creation) as &quot;token&quot; field and git ref name as &quot;ref&quot; field in the %params hash. You can also pass variables to be set in a pipeline in the &quot;variables&quot; field. Example:</p>  <pre>    my $pipeline = $api-&gt;trigger_pipeline(
        $project_id,
        {
            token =&gt; 'd69dba9162ab6ac72fa0993496286ada',
            'ref' =&gt; 'master',
            variables =&gt; {
                variable1 =&gt; 'value1',
                variable2 =&gt; 'value2',
            },
        },
    );
    </pre> <p>Read more at &lt;https://docs.gitlab.com/ce/ci/triggers/#triggering-a-pipeline&gt;.</p> </dd>
</dl> <h3>Pipeline schedules</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/pipeline_schedules.html&gt;.</p>
<dl> 
<dt>pipeline_schedules</dt> 
<dd> <pre>    my $schedules = $api-&gt;pipeline_schedules(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/pipeline_schedules&quot; and returns the decoded response content.</p> </dd> 
<dt>pipeline_schedule</dt> 
<dd> <pre>    my $schedule = $api-&gt;pipeline_schedule(
        $project_id,
        $pipeline_schedule_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/pipeline_schedules/:pipeline_schedule_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_pipeline_schedule</dt> 
<dd> <pre>    my $schedule = $api-&gt;create_pipeline_schedule(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/pipeline_schedules&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_pipeline_schedule</dt> 
<dd> <pre>    my $schedule = $api-&gt;edit_pipeline_schedule(
        $project_id,
        $pipeline_schedule_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/pipeline_schedules/:pipeline_schedule_id&quot; and returns the decoded response content.</p> </dd> 
<dt>take_ownership_of_pipeline_schedule</dt> 
<dd> <pre>    my $schedule = $api-&gt;take_ownership_of_pipeline_schedule(
        $project_id,
        $pipeline_schedule_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/pipeline_schedules/:pipeline_schedule_id/take_ownership&quot; and returns the decoded response content.</p> </dd> 
<dt>run_pipeline_schedule</dt> 
<dd> <pre>    my $variable = $api-&gt;run_pipeline_schedule(
        $project_id,
        $pipeline_schedule_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/pipeline_schedules/:pipeline_schedule_id/play&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_pipeline_schedule</dt> 
<dd> <pre>    my $schedule = $api-&gt;delete_pipeline_schedule(
        $project_id,
        $pipeline_schedule_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/pipeline_schedules/:pipeline_schedule_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_pipeline_schedule_variable</dt> 
<dd> <pre>    my $variable = $api-&gt;create_pipeline_schedule_variable(
        $project_id,
        $pipeline_schedule_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/pipeline_schedules/:pipeline_schedule_id/variables&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_pipeline_schedule_variable</dt> 
<dd> <pre>    my $variable = $api-&gt;edit_pipeline_schedule_variable(
        $project_id,
        $pipeline_schedule_id,
        $variable_key,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/pipeline_schedules/:pipeline_schedule_id/variables/:variable_key&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_pipeline_schedule_variable</dt> 
<dd> <pre>    my $variable = $api-&gt;delete_pipeline_schedule_variable(
        $project_id,
        $pipeline_schedule_id,
        $variable_key,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/pipeline_schedules/:pipeline_schedule_id/variables/:variable_key&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Projects</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/projects.html&gt;.</p>
<dl> 
<dt>projects</dt> 
<dd> <pre>    my $projects = $api-&gt;projects(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects&quot; and returns the decoded response content.</p> </dd> 
<dt>user_projects</dt> 
<dd> <pre>    my $projects = $api-&gt;user_projects(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/projects&quot; and returns the decoded response content.</p> </dd> 
<dt>project</dt> 
<dd> <pre>    my $project = $api-&gt;project(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id&quot; and returns the decoded response content.</p> </dd> 
<dt>project_users</dt> 
<dd> <pre>    my $users = $api-&gt;project_users(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/users&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project</dt> 
<dd> <pre>    my $project = $api-&gt;create_project(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project_for_user</dt> 
<dd> <pre>    $api-&gt;create_project_for_user(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/user/:user_id&quot;.</p> </dd> 
<dt>edit_project</dt> 
<dd> <pre>    $api-&gt;edit_project(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id&quot;.</p> </dd> 
<dt>edit_project_multipart</dt> 
<dd> <pre>    $api-&gt;edit_project_multipart(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id&quot;.</p> <p>The request will have &quot;multipart/form-data&quot; header set for uploading files.</p> </dd> 
<dt>fork_project</dt> 
<dd> <pre>    $api-&gt;fork_project(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/fork&quot;.</p> </dd> 
<dt>project_forks</dt> 
<dd> <pre>    my $forks = $api-&gt;project_forks(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/forks&quot; and returns the decoded response content.</p> </dd> 
<dt>start_project</dt> 
<dd> <pre>    my $project = $api-&gt;start_project(
        $project_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/star&quot; and returns the decoded response content.</p> </dd> 
<dt>unstar_project</dt> 
<dd> <pre>    my $project = $api-&gt;unstar_project(
        $project_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/unstar&quot; and returns the decoded response content.</p> </dd> 
<dt>project_languages</dt> 
<dd> <pre>    my $languages = $api-&gt;project_languages(
        $project_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/languages&quot; and returns the decoded response content.</p> </dd> 
<dt>archive_project</dt> 
<dd> <pre>    my $project = $api-&gt;archive_project(
        $project_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/archive&quot; and returns the decoded response content.</p> </dd> 
<dt>unarchive_project</dt> 
<dd> <pre>    my $project = $api-&gt;unarchive_project(
        $project_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/unarchive&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_project</dt> 
<dd> <pre>    $api-&gt;delete_project(
        $project_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id&quot;.</p> </dd> 
<dt>upload_file_to_project</dt> 
<dd> <pre>    my $upload = $api-&gt;upload_file_to_project(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/uploads&quot; and returns the decoded response content.</p> <p>The &quot;file&quot; parameter must point to a readable file on the local filesystem.</p> </dd> 
<dt>share_project_with_group</dt> 
<dd> <pre>    $api-&gt;share_project_with_group(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/share&quot;.</p> </dd> 
<dt>unshare_project_with_group</dt> 
<dd> <pre>    $api-&gt;unshare_project_with_group(
        $project_id,
        $group_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/share/:group_id&quot;.</p> </dd> 
<dt>project_hooks</dt> 
<dd> <pre>    my $hooks = $api-&gt;project_hooks(
        $project_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/hooks&quot; and returns the decoded response content.</p> </dd> 
<dt>project_hook</dt> 
<dd> <pre>    my $hook = $api-&gt;project_hook(
        $project_id,
        $hook_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/hooks/:hook_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project_hook</dt> 
<dd> <pre>    my $hook = $api-&gt;create_project_hook(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/hooks&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_project_hook</dt> 
<dd> <pre>    my $hook = $api-&gt;edit_project_hook(
        $project_id,
        $hook_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/hooks/:hook_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_project_hook</dt> 
<dd> <pre>    $api-&gt;delete_project_hook(
        $project_id,
        $hook_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/hooks/:hook_id&quot;.</p> </dd> 
<dt>set_project_fork</dt> 
<dd> <pre>    $api-&gt;set_project_fork(
        $project_id,
        $from_project_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/fork/:from_project_id&quot;.</p> </dd> 
<dt>clear_project_fork</dt> 
<dd> <pre>    $api-&gt;clear_project_fork(
        $project_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/fork&quot;.</p> </dd> 
<dt>start_housekeeping</dt> 
<dd> <pre>    $api-&gt;start_housekeeping(
        $project_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/housekeeping&quot;.</p> </dd> 
<dt>transfer_project_to_namespace</dt> 
<dd> <pre>    $api-&gt;transfer_project_to_namespace(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/transfer&quot;.</p> </dd>
</dl> <h3>Project access requests</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/access_requests.html&gt;.</p>
<dl> 
<dt>project_access_requests</dt> 
<dd> <pre>    my $requests = $api-&gt;project_access_requests(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/access_requests&quot; and returns the decoded response content.</p> </dd> 
<dt>request_project_access</dt> 
<dd> <pre>    my $request = $api-&gt;request_project_access(
        $project_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/access_requests&quot; and returns the decoded response content.</p> </dd> 
<dt>approve_project_access</dt> 
<dd> <pre>    my $request = $api-&gt;approve_project_access(
        $project_id,
        $user_id,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/access_requests/:user_id/approve&quot; and returns the decoded response content.</p> </dd> 
<dt>deny_project_access</dt> 
<dd> <pre>    $api-&gt;deny_project_access(
        $project_id,
        $user_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/access_requests/:user_id&quot;.</p> </dd>
</dl> <h3>Project badges</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/project_badges.html&gt;.</p>
<dl> 
<dt>project_badges</dt> 
<dd> <pre>    my $badges = $api-&gt;project_badges(
        $project_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/badges&quot; and returns the decoded response content.</p> </dd> 
<dt>project_badge</dt> 
<dd> <pre>    my $badge = $api-&gt;project_badge(
        $project_id,
        $badge_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/badges/:badge_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project_badge</dt> 
<dd> <pre>    my $badge = $api-&gt;create_project_badge(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/badges&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_project_badge</dt> 
<dd> <pre>    my $badge = $api-&gt;edit_project_badge(
        $project_id,
        $badge_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/badges/:badge_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_project_badge</dt> 
<dd> <pre>    $api-&gt;delete_project_badge(
        $project_id,
        $badge_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/badges/:badge_id&quot;.</p> </dd> 
<dt>preview_project_badge</dt> 
<dd> <pre>    my $preview = $api-&gt;preview_project_badge(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/badges/render&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Project import/export</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/project_import_export.html&gt;.</p>
<dl> 
<dt>schedule_project_export</dt> 
<dd> <pre>    $api-&gt;schedule_project_export(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/export&quot;.</p> </dd> 
<dt>project_export_status</dt> 
<dd> <pre>    my $status = $api-&gt;project_export_status(
        $project_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/export&quot; and returns the decoded response content.</p> </dd> 
<dt>download_project_export</dt> 
<dd> <pre>    my $download = $api-&gt;download_project_export(
        $project_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/export/download&quot; and returns the decoded response content.</p> </dd> 
<dt>schedule_project_import</dt> 
<dd> <pre>    $api-&gt;schedule_project_import(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/import&quot;.</p> </dd> 
<dt>project_import_status</dt> 
<dd> <pre>    my $status = $api-&gt;project_import_status(
        $project_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/import&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Project members</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/members.html&gt;.</p>
<dl> 
<dt>project_members</dt> 
<dd> <pre>    my $members = $api-&gt;project_members(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/members&quot; and returns the decoded response content.</p> </dd> 
<dt>all_project_members</dt> 
<dd> <pre>    my $members = $api-&gt;all_project_members(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/members/all&quot; and returns the decoded response content.</p> </dd> 
<dt>project_member</dt> 
<dd> <pre>    my $member = $api-&gt;project_member(
        $project_id,
        $user_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/members/:user_id&quot; and returns the decoded response content.</p> </dd> 
<dt>add_project_member</dt> 
<dd> <pre>    my $member = $api-&gt;add_project_member(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/members&quot; and returns the decoded response content.</p> </dd> 
<dt>update_project_member</dt> 
<dd> <pre>    my $member = $api-&gt;update_project_member(
        $project_id,
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/members/:user_id&quot; and returns the decoded response content.</p> </dd> 
<dt>remove_project_member</dt> 
<dd> <pre>    $api-&gt;remove_project_member(
        $project_id,
        $user_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/members/:user_id&quot;.</p> </dd>
</dl> <h3>Project snippets</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/project_snippets.html&gt;.</p>
<dl> 
<dt>project_snippets</dt> 
<dd> <pre>    my $snippets = $api-&gt;project_snippets(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/snippets&quot; and returns the decoded response content.</p> </dd> 
<dt>project_snippet</dt> 
<dd> <pre>    my $snippet = $api-&gt;project_snippet(
        $project_id,
        $snippet_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/snippets/:snippet_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_project_snippet</dt> 
<dd> <pre>    $api-&gt;create_project_snippet(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/snippets&quot;.</p> </dd> 
<dt>edit_project_snippet</dt> 
<dd> <pre>    $api-&gt;edit_project_snippet(
        $project_id,
        $snippet_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/snippets/:snippet_id&quot;.</p> </dd> 
<dt>delete_project_snippet</dt> 
<dd> <pre>    $api-&gt;delete_project_snippet(
        $project_id,
        $snippet_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/snippets/:snippet_id&quot;.</p> </dd> 
<dt>project_snippet_content</dt> 
<dd> <pre>    my $content = $api-&gt;project_snippet_content(
        $project_id,
        $snippet_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/snippets/:snippet_id/raw&quot; and returns the decoded response content.</p> </dd> 
<dt>project_snippet_user_agent_detail</dt> 
<dd> <pre>    my $user_agent = $api-&gt;project_snippet_user_agent_detail(
        $project_id,
        $snippet_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/snippets/:snippet_id/user_agent_detail&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Protected branches</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/protected_branches.html&gt;.</p>
<dl> 
<dt>protected_branches</dt> 
<dd> <pre>    my $branches = $api-&gt;protected_branches(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/protected_branches&quot; and returns the decoded response content.</p> </dd> 
<dt>protected_branch</dt> 
<dd> <pre>    my $branch = $api-&gt;protected_branch(
        $project_id,
        $branch_name,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/protected_branches/:branch_name&quot; and returns the decoded response content.</p> </dd> 
<dt>protect_branch</dt> 
<dd> <pre>    my $branch = $api-&gt;protect_branch(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/protected_branches&quot; and returns the decoded response content.</p> </dd> 
<dt>unprotect_branch</dt> 
<dd> <pre>    $api-&gt;unprotect_branch(
        $project_id,
        $branch_name,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/protected_branches/:branch_name&quot;.</p> </dd>
</dl> <h3>Protected tags</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/protected_tags.html&gt;.</p>
<dl> 
<dt>protected_tags</dt> 
<dd> <pre>    my $tags = $api-&gt;protected_tags(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/protected_tags&quot; and returns the decoded response content.</p> </dd> 
<dt>protected_tag</dt> 
<dd> <pre>    my $tag = $api-&gt;protected_tag(
        $project_id,
        $tag_name,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/protected_tags/:tag_name&quot; and returns the decoded response content.</p> </dd> 
<dt>protect_tag</dt> 
<dd> <pre>    my $tag = $api-&gt;protect_tag(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/protected_tags&quot; and returns the decoded response content.</p> </dd> 
<dt>unprotect_tag</dt> 
<dd> <pre>    $api-&gt;unprotect_tag(
        $project_id,
        $tag_name,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/protected_tags/:tag_name&quot;.</p> </dd>
</dl> <h3>Releases</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/releases/index.html&gt;.</p>
<dl> 
<dt>releases</dt> 
<dd> <pre>    my $releases = $api-&gt;releases(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/releases&quot; and returns the decoded response content.</p> </dd> 
<dt>release</dt> 
<dd> <pre>    my $release = $api-&gt;release(
        $project_id,
        $tag_name,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/releases/:tag_name&quot; and returns the decoded response content.</p> </dd> 
<dt>create_release</dt> 
<dd> <pre>    my $release = $api-&gt;create_release(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/releases&quot; and returns the decoded response content.</p> </dd> 
<dt>update_release</dt> 
<dd> <pre>    my $release = $api-&gt;update_release(
        $project_id,
        $tag_name,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/releases/:tag_name&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_release</dt> 
<dd> <pre>    my $release = $api-&gt;delete_release(
        $project_id,
        $tag_name,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/releases/:tag_name&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Release Links</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/releases/links.html&gt;.</p>
<dl> 
<dt>release_links</dt> 
<dd> <pre>    my $links = $api-&gt;release_links(
        $project_id,
        $tag_name,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/releases/:tag_name/assets/links&quot; and returns the decoded response content.</p> </dd> 
<dt>release_link</dt> 
<dd> <pre>    my $link = $api-&gt;release_link(
        $project_id,
        $tag_name,
        $link_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/releases/:tag_name/assets/links/:link_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_release_link</dt> 
<dd> <pre>    my $link = $api-&gt;create_release_link(
        $project_id,
        $tag_name,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/releases/:tag_name/assets/links&quot; and returns the decoded response content.</p> </dd> 
<dt>update_release_link</dt> 
<dd> <pre>    my $link = $api-&gt;update_release_link(
        $project_id,
        $tag_name,
        $link_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/releases/:tag_name/assets/links/:link_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_release_link</dt> 
<dd> <pre>    my $link = $api-&gt;delete_release_link(
        $project_id,
        $tag_name,
        $link_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/releases/:tag_name/assets/links/:link_id&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Remote Mirrors</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/remote_mirrors.html&gt;.</p>
<dl> 
<dt>remote_mirrors</dt> 
<dd> <pre>    my $mirrors = $api-&gt;remote_mirrors(
        $project_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/remote_mirrors&quot; and returns the decoded response content.</p> </dd> 
<dt>create_remote_mirror</dt> 
<dd> <pre>    my $mirror = $api-&gt;create_remote_mirror(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/remote_mirrors&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_remote_mirror</dt> 
<dd> <pre>    my $mirror = $api-&gt;edit_remote_mirror(
        $project_id,
        $mirror_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/remote_mirrors/:mirror_id&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Repositories</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/repositories.html&gt;.</p>
<dl> 
<dt>tree</dt> 
<dd> <pre>    my $tree = $api-&gt;tree(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/tree&quot; and returns the decoded response content.</p> </dd> 
<dt>blob</dt> 
<dd> <pre>    my $blob = $api-&gt;blob(
        $project_id,
        $sha,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/blobs/:sha&quot; and returns the decoded response content.</p> </dd> 
<dt>raw_blob</dt> 
<dd> <pre>    my $raw_blob = $api-&gt;raw_blob(
        $project_id,
        $sha,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/blobs/:sha/raw&quot; and returns the decoded response content.</p> </dd> 
<dt>archive</dt> 
<dd> <pre>    my $archive = $api-&gt;archive(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/archive&quot; and returns the raw response content.</p> </dd> 
<dt>compare</dt> 
<dd> <pre>    my $comparison = $api-&gt;compare(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/compare&quot; and returns the decoded response content.</p> </dd> 
<dt>contributors</dt> 
<dd> <pre>    my $contributors = $api-&gt;contributors(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/contributors&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Repository files</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/repository_files.html&gt;.</p>
<dl> 
<dt>file</dt> 
<dd> <pre>    my $file = $api-&gt;file(
        $project_id,
        $file_path,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/files/:file_path&quot; and returns the decoded response content.</p> </dd> 
<dt>raw_file</dt> 
<dd> <pre>    my $content = $api-&gt;raw_file(
        $project_id,
        $file_path,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/files/:file_path/raw&quot; and returns the raw response content.</p> </dd> 
<dt>create_file</dt> 
<dd> <pre>    $api-&gt;create_file(
        $project_id,
        $file_path,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/repository/files/:file_path&quot;.</p> </dd> 
<dt>edit_file</dt> 
<dd> <pre>    $api-&gt;edit_file(
        $project_id,
        $file_path,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/repository/files/:file_path&quot;.</p> </dd> 
<dt>delete_file</dt> 
<dd> <pre>    $api-&gt;delete_file(
        $project_id,
        $file_path,
        \%params,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/repository/files/:file_path&quot;.</p> </dd>
</dl> <h3>Runners</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/runners.html&gt;.</p>
<dl> 
<dt>runners</dt> 
<dd> <pre>    my $runners = $api-&gt;runners(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;runners&quot; and returns the decoded response content.</p> </dd> 
<dt>all_runners</dt> 
<dd> <pre>    my $runners = $api-&gt;all_runners(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;runners/all&quot; and returns the decoded response content.</p> </dd> 
<dt>runner</dt> 
<dd> <pre>    my $runner = $api-&gt;runner(
        $runner_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;runners/:runner_id&quot; and returns the decoded response content.</p> </dd> 
<dt>update_runner</dt> 
<dd> <pre>    my $runner = $api-&gt;update_runner(
        $runner_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;runners/:runner_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_runner</dt> 
<dd> <pre>    $api-&gt;delete_runner(
        $runner_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;runners/:runner_id&quot;.</p> </dd> 
<dt>runner_jobs</dt> 
<dd> <pre>    my $jobs = $api-&gt;runner_jobs(
        $runner_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;runners/:runner_id/jobs&quot; and returns the decoded response content.</p> </dd> 
<dt>project_runners</dt> 
<dd> <pre>    my $runners = $api-&gt;project_runners(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/runners&quot; and returns the decoded response content.</p> </dd> 
<dt>enable_project_runner</dt> 
<dd> <pre>    my $runner = $api-&gt;enable_project_runner(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/runners&quot; and returns the decoded response content.</p> </dd> 
<dt>disable_project_runner</dt> 
<dd> <pre>    my $runner = $api-&gt;disable_project_runner(
        $project_id,
        $runner_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/runners/:runner_id&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Search</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/search.html&gt;.</p>
<dl> 
<dt>search</dt> 
<dd> <pre>    my $results = $api-&gt;search(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;search&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Services</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/services.html&gt;.</p>
<dl> 
<dt>project_service</dt> 
<dd> <pre>    my $service = $api-&gt;project_service(
        $project_id,
        $service_name,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/services/:service_name&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_project_service</dt> 
<dd> <pre>    $api-&gt;edit_project_service(
        $project_id,
        $service_name,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/services/:service_name&quot;.</p> </dd> 
<dt>delete_project_service</dt> 
<dd> <pre>    $api-&gt;delete_project_service(
        $project_id,
        $service_name,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/services/:service_name&quot;.</p> </dd>
</dl> <h3>Application settings</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/settings.html&gt;.</p>
<dl> 
<dt>settings</dt> 
<dd> <pre>    my $settings = $api-&gt;settings();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;application/settings&quot; and returns the decoded response content.</p> </dd> 
<dt>update_settings</dt> 
<dd> <pre>    my $settings = $api-&gt;update_settings(
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;application/settings&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Application statistics</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/statistics.html&gt;.</p>
<dl> 
<dt>statistics</dt> 
<dd> <pre>    my $statistics = $api-&gt;statistics();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;application/statistics&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Sidekiq Metrics</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/sidekiq_metrics.html&gt;.</p>
<dl> 
<dt>queue_metrics</dt> 
<dd> <pre>    my $metrics = $api-&gt;queue_metrics();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;sidekiq/queue_metrics&quot; and returns the decoded response content.</p> </dd> 
<dt>process_metrics</dt> 
<dd> <pre>    my $metrics = $api-&gt;process_metrics();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;sidekiq/process_metrics&quot; and returns the decoded response content.</p> </dd> 
<dt>job_stats</dt> 
<dd> <pre>    my $stats = $api-&gt;job_stats();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;sidekiq/job_stats&quot; and returns the decoded response content.</p> </dd> 
<dt>compound_metrics</dt> 
<dd> <pre>    my $metrics = $api-&gt;compound_metrics();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;sidekiq/compound_metrics&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>System hooks</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/system_hooks.html&gt;.</p>
<dl> 
<dt>hooks</dt> 
<dd> <pre>    my $hooks = $api-&gt;hooks(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;hooks&quot; and returns the decoded response content.</p> </dd> 
<dt>create_hook</dt> 
<dd> <pre>    $api-&gt;create_hook(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;hooks&quot;.</p> </dd> 
<dt>test_hook</dt> 
<dd> <pre>    my $hook = $api-&gt;test_hook(
        $hook_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;hooks/:hook_id&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_hook</dt> 
<dd> <pre>    $api-&gt;delete_hook(
        $hook_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;hooks/:hook_id&quot;.</p> </dd>
</dl> <h3>Tags</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/tags.html&gt;.</p>
<dl> 
<dt>tags</dt> 
<dd> <pre>    my $tags = $api-&gt;tags(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/tags&quot; and returns the decoded response content.</p> </dd> 
<dt>tag</dt> 
<dd> <pre>    my $tag = $api-&gt;tag(
        $project_id,
        $tag_name,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/repository/tags/:tag_name&quot; and returns the decoded response content.</p> </dd> 
<dt>create_tag</dt> 
<dd> <pre>    my $tag = $api-&gt;create_tag(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/repository/tags&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_tag</dt> 
<dd> <pre>    $api-&gt;delete_tag(
        $project_id,
        $tag_name,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/repository/tags/:tag_name&quot;.</p> </dd> 
<dt>create_tag_release</dt> 
<dd> <pre>    my $release = $api-&gt;create_tag_release(
        $project_id,
        $tag_name,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/repository/tags/:tag_name/release&quot; and returns the decoded response content.</p> </dd> 
<dt>update_tag_release</dt> 
<dd> <pre>    my $release = $api-&gt;update_tag_release(
        $project_id,
        $tag_name,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/repository/tags/:tag_name/release&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Todos</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/todos.html&gt;.</p>
<dl> 
<dt>todos</dt> 
<dd> <pre>    my $todos = $api-&gt;todos(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;todos&quot; and returns the decoded response content.</p> </dd> 
<dt>mark_todo_done</dt> 
<dd> <pre>    my $todo = $api-&gt;mark_todo_done(
        $todo_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;todos/:todo_id/mark_as_done&quot; and returns the decoded response content.</p> </dd> 
<dt>mark_all_todos_done</dt> 
<dd> <pre>    $api-&gt;mark_all_todos_done();
    </pre> <p>Sends a &quot;POST&quot; request to &quot;todos/mark_as_done&quot;.</p> </dd>
</dl> <h3>Users</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/users.html&gt;.</p>
<dl> 
<dt>users</dt> 
<dd> <pre>    my $users = $api-&gt;users(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users&quot; and returns the decoded response content.</p> </dd> 
<dt>user</dt> 
<dd> <pre>    my $user = $api-&gt;user(
        $user_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_user</dt> 
<dd> <pre>    $api-&gt;create_user(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users&quot;.</p> </dd> 
<dt>edit_user</dt> 
<dd> <pre>    $api-&gt;edit_user(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;users/:user_id&quot;.</p> </dd> 
<dt>delete_user</dt> 
<dd> <pre>    $api-&gt;delete_user(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;users/:user_id&quot;.</p> </dd> 
<dt>current_user</dt> 
<dd> <pre>    my $user = $api-&gt;current_user();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;user&quot; and returns the decoded response content.</p> </dd> 
<dt>current_user_ssh_keys</dt> 
<dd> <pre>    my $keys = $api-&gt;current_user_ssh_keys(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;user/keys&quot; and returns the decoded response content.</p> </dd> 
<dt>user_ssh_keys</dt> 
<dd> <pre>    my $keys = $api-&gt;user_ssh_keys(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/keys&quot; and returns the decoded response content.</p> </dd> 
<dt>user_ssh_key</dt> 
<dd> <pre>    my $key = $api-&gt;user_ssh_key(
        $key_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;user/keys/:key_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_current_user_ssh_key</dt> 
<dd> <pre>    $api-&gt;create_current_user_ssh_key(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;user/keys&quot;.</p> </dd> 
<dt>create_user_ssh_key</dt> 
<dd> <pre>    $api-&gt;create_user_ssh_key(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/keys&quot;.</p> </dd> 
<dt>delete_current_user_ssh_key</dt> 
<dd> <pre>    $api-&gt;delete_current_user_ssh_key(
        $key_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;user/keys/:key_id&quot;.</p> </dd> 
<dt>delete_user_ssh_key</dt> 
<dd> <pre>    $api-&gt;delete_user_ssh_key(
        $user_id,
        $key_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;users/:user_id/keys/:key_id&quot;.</p> </dd> 
<dt>current_user_gpg_keys</dt> 
<dd> <pre>    my $keys = $api-&gt;current_user_gpg_keys(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;user/gpg_keys&quot; and returns the decoded response content.</p> </dd> 
<dt>current_user_gpg_key</dt> 
<dd> <pre>    my $key = $api-&gt;current_user_gpg_key(
        $key_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;user/gpg_keys/:key_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_current_user_gpg_key</dt> 
<dd> <pre>    $api-&gt;create_current_user_gpg_key(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;user/gpg_keys&quot;.</p> </dd> 
<dt>delete_current_user_gpg_key</dt> 
<dd> <pre>    $api-&gt;delete_current_user_gpg_key(
        $key_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;user/gpg_keys/:key_id&quot;.</p> </dd> 
<dt>user_gpg_keys</dt> 
<dd> <pre>    my $keys = $api-&gt;user_gpg_keys(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/gpg_keys&quot; and returns the decoded response content.</p> </dd> 
<dt>user_gpg_key</dt> 
<dd> <pre>    my $key = $api-&gt;user_gpg_key(
        $user_id,
        $key_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/gpg_keys/:key_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_user_gpg_key</dt> 
<dd> <pre>    my $keys = $api-&gt;create_user_gpg_key(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/gpg_keys&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_user_gpg_key</dt> 
<dd> <pre>    $api-&gt;delete_user_gpg_key(
        $user_id,
        $key_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;users/:user_id/gpg_keys/:key_id&quot;.</p> </dd> 
<dt>current_user_emails</dt> 
<dd> <pre>    my $emails = $api-&gt;current_user_emails(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;user/emails&quot; and returns the decoded response content.</p> </dd> 
<dt>user_emails</dt> 
<dd> <pre>    my $emails = $api-&gt;user_emails(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/emails&quot; and returns the decoded response content.</p> </dd> 
<dt>current_user_email</dt> 
<dd> <pre>    my $email = $api-&gt;current_user_email(
        $email_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;user/emails/:email_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_current_user_email</dt> 
<dd> <pre>    my $email = $api-&gt;create_current_user_email(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;user/emails&quot; and returns the decoded response content.</p> </dd> 
<dt>create_user_email</dt> 
<dd> <pre>    my $email = $api-&gt;create_user_email(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/emails&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_current_user_email</dt> 
<dd> <pre>    $api-&gt;delete_current_user_email(
        $email_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;user/emails/:email_id&quot;.</p> </dd> 
<dt>delete_user_email</dt> 
<dd> <pre>    $api-&gt;delete_user_email(
        $user_id,
        $email_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;users/:user_id/emails/:email_id&quot;.</p> </dd> 
<dt>block_user</dt> 
<dd> <pre>    my $success = $api-&gt;block_user(
        $user_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/block&quot; and returns the decoded response content.</p> </dd> 
<dt>unblock_user</dt> 
<dd> <pre>    my $success = $api-&gt;unblock_user(
        $user_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/unblock&quot; and returns the decoded response content.</p> </dd> 
<dt>approve_user</dt> 
<dd> <pre>    $api-&gt;approve_user(
        $user_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/approve&quot;.</p> </dd> 
<dt>reject_user</dt> 
<dd> <pre>    $api-&gt;reject_user(
        $user_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/reject&quot;.</p> </dd> 
<dt>activate_user</dt> 
<dd> <pre>    $api-&gt;activate_user(
        $user_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/activate&quot;.</p> </dd> 
<dt>deactivate_user</dt> 
<dd> <pre>    $api-&gt;deactivate_user(
        $user_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/deactivate&quot;.</p> </dd> 
<dt>ban_user</dt> 
<dd> <pre>    $api-&gt;ban_user(
        $user_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/ban&quot;.</p> </dd> 
<dt>unban_user</dt> 
<dd> <pre>    $api-&gt;unban_user(
        $user_id,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/unban&quot;.</p> </dd> 
<dt>user_impersonation_tokens</dt> 
<dd> <pre>    my $tokens = $api-&gt;user_impersonation_tokens(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/impersonation_tokens&quot; and returns the decoded response content.</p> </dd> 
<dt>user_impersonation_token</dt> 
<dd> <pre>    my $token = $api-&gt;user_impersonation_token(
        $user_id,
        $impersonation_token_id,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/impersonation_tokens/:impersonation_token_id&quot; and returns the decoded response content.</p> </dd> 
<dt>create_user_impersonation_token</dt> 
<dd> <pre>    my $token = $api-&gt;create_user_impersonation_token(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;users/:user_id/impersonation_tokens&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_user_impersonation_token</dt> 
<dd> <pre>    $api-&gt;delete_user_impersonation_token(
        $user_id,
        $impersonation_token_id,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;users/:user_id/impersonation_tokens/:impersonation_token_id&quot;.</p> </dd> 
<dt>all_user_activities</dt> 
<dd> <pre>    my $activities = $api-&gt;all_user_activities(
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;user/activities&quot; and returns the decoded response content.</p> </dd> 
<dt>user_memberships</dt> 
<dd> <pre>    my $memberships = $api-&gt;user_memberships(
        $user_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;users/:user_id/memberships&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Validate the .gitlab-ci.yml</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/lint.html&gt;.</p>
<dl> 
<dt>lint</dt> 
<dd> <pre>    my $result = $api-&gt;lint(
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;lint&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Version</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/version.html&gt;.</p>
<dl> 
<dt>version</dt> 
<dd> <pre>    my $version = $api-&gt;version();
    </pre> <p>Sends a &quot;GET&quot; request to &quot;version&quot; and returns the decoded response content.</p> </dd>
</dl> <h3>Wikis</h3>
<p>See &lt;https://docs.gitlab.com/ce/api/wikis.html&gt;.</p>
<dl> 
<dt>wiki_pages</dt> 
<dd> <pre>    my $pages = $api-&gt;wiki_pages(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/wikis&quot; and returns the decoded response content.</p> </dd> 
<dt>wiki_page</dt> 
<dd> <pre>    my $pages = $api-&gt;wiki_page(
        $project_id,
        $slug,
    );
    </pre> <p>Sends a &quot;GET&quot; request to &quot;projects/:project_id/wikis/:slug&quot; and returns the decoded response content.</p> </dd> 
<dt>create_wiki_page</dt> 
<dd> <pre>    my $page = $api-&gt;create_wiki_page(
        $project_id,
        \%params,
    );
    </pre> <p>Sends a &quot;POST&quot; request to &quot;projects/:project_id/wikis&quot; and returns the decoded response content.</p> </dd> 
<dt>edit_wiki_page</dt> 
<dd> <pre>    my $page = $api-&gt;edit_wiki_page(
        $project_id,
        $slug,
        \%params,
    );
    </pre> <p>Sends a &quot;PUT&quot; request to &quot;projects/:project_id/wikis/:slug&quot; and returns the decoded response content.</p> </dd> 
<dt>delete_wiki_page</dt> 
<dd> <pre>    $api-&gt;delete_wiki_page(
        $project_id,
        $slug,
    );
    </pre> <p>Sends a &quot;DELETE&quot; request to &quot;projects/:project_id/wikis/:slug&quot;.</p> </dd>
</dl> <h2>CONTRIBUTING</h2>
<p>This module is auto-generated from a set of YAML files defining the interface of GitLab's API. If you'd like to contribute to this module then please feel free to make a fork on GitHub &lt;https://github.com/bluefeet/GitLab-API-v4&gt; and submit a pull request, just make sure you edit the files in the &quot;authors/&quot; directory instead of &quot;lib/GitLab/API/v4.pm&quot; directly.</p>
<p>Please see &lt;https://github.com/bluefeet/GitLab-API-v4/blob/master/author/README.pod&gt; for more information.</p>
<p>Alternatively, you can open a ticket &lt;https://github.com/bluefeet/GitLab-API-v4/issues&gt;.</p> <h2>SUPPORT</h2>
<p>Please submit bugs and feature requests to the GitLab-API-v4 GitHub issue tracker:</p>
<p>&lt;https://github.com/bluefeet/GitLab-API-v4/issues&gt;</p> <h2>AUTHOR</h2>
<pre>    Aran Clary Deltac &lt;bluefeet@gmail.com&gt;
</pre> <h2>CONTRIBUTORS</h2>
<pre>    Dotan Dimet &lt;dotan@corky.net&gt;
    Nigel Gregoire &lt;nigelgregoire@gmail.com&gt;
    trunov-ms &lt;trunov.ms@gmail.com&gt;
    Marek R. Sotola &lt;Marek.R.Sotola@nasa.gov&gt;
    Jose Joaquin Atria &lt;jjatria@gmail.com&gt;
    Dave Webb &lt;github@d5ve.com&gt;
    Simon Ruderich &lt;simon@ruderich.org&gt;
    royce55 &lt;royce@ecs.vuw.ac.nz&gt;
    gregor herrmann &lt;gregoa@debian.org&gt;
    Luc Didry &lt;luc@didry.org&gt;
    Kieren Diment &lt;kieren.diment@staples.com.au&gt;
    Dmitry Frolov &lt;dmitry.frolov@gmail.com&gt;
    Thomas Klausner &lt;domm@plix.at&gt;
    Graham Knop &lt;haarg@haarg.org&gt;
    Stig Palmquist &lt;git@stig.io&gt;
    Dan Book &lt;grinnz@grinnz.com&gt;
    James Wright &lt;jwright@ecstuning.com&gt;
    Jonathan Taylor &lt;jon@stackhaus.com&gt;
    g0t mi1k &lt;have.you.g0tmi1k@gmail.com&gt;
</pre> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
