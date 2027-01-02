---
title: "Net::GitHub::V3(3)"
name: "net-github-v3"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3/"
description: "Net::GitHub::V3 – Github API v3"
---

<p>Net::GitHub::V3 – Github API v3</p> <h2>SYNOPSIS</h2>
<p>Prefer:</p><pre><code>    use Net::GitHub;
    my $gh = Net::GitHub-&gt;new(
        version =&gt; 3,
        login =&gt; 'fayland', pass =&gt; 'mypass',
        # or
        # access_token =&gt; $oauth_token
    );</code></pre><p>Or:</p><pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new(
        login =&gt; 'fayland', pass =&gt; 'mypass',
        # or
        # access_token =&gt; $oauth_token
    );</code></pre><h2>DESCRIPTION</h2>
<p>&lt;http://developer.github.com/v3/&gt;</p> <h3>ATTRIBUTES</h3>
<p><i>Authentication</i></p>
<p>There are two ways to authenticate through GitHub API v3:</p>
<dl> 
<dt>login/pass</dt> 
<dd> <pre>    my $gh = Net::GitHub::V3-&gt;new( login =&gt; $ENV{GITHUB_USER}, pass =&gt; $ENV{GITHUB_PASS} );
    </pre> </dd> 
<dt>access_token</dt> 
<dd> <pre>    my $gh = Net::GitHub-&gt;new( access_token =&gt; $ENV{GITHUB_ACCESS_TOKEN} );
    </pre> </dd>
</dl>
<p><i>raw_response</i></p>

<pre>    my $gh = Net::GitHub-&gt;new(
        # login/pass or access_token
        raw_response =&gt; 1
    );
</pre>
<p>return raw HTTP::Response object</p>
<p><i>raw_string</i></p>

<pre>    my $gh = Net::GitHub-&gt;new(
        # login/pass or access_token
        raw_string =&gt; 1
    );
</pre>
<p>return HTTP::Response response content as string</p>
<p><i>api_throttle</i></p>

<pre>    my $gh = Net::GitHub-&gt;new(
        # login/pass or access_token
        api_throttle =&gt; 0
    );
</pre>
<p>To disable call rate limiting (e.g. if your account is whitelisted), set <b>api_throttle</b> to 0.</p>
<p><i>RaiseError</i></p>
<p>By default, error responses are propagated to the user as they are received from the API. By switching <b>RaiseError</b> on you can make the be turned into exceptions instead, so that you don't have to check for error response after every call.</p>
<p><i>Iterating over pages: next_url, last_url, prev_url, first_url, per_page</i></p>
<p>Any methods which return multiple results <i>may</i> be paginated. After performing a query you should check to see if there are more results. These attributes will be reset for each query.</p>
<p>The predicates to check these attributes are &quot;has_next_page&quot;, &quot;has_last_page&quot;, &quot;has_prev_page&quot; and &quot;has_first_page&quot;.</p>
<p>&quot;per_page&quot; defaults to 100. It will be applied to GET urls no matter it supports or not.</p>
<p>See Github's documentation: &lt;http://developer.github.com/v3/#pagination&gt;</p>

<pre>  my @issues = $gh-&gt;issue-&gt;repos_issues;
  while ($gh-&gt;issue-&gt;has_next_page) {
      push @issues, $gh-&gt;issue-&gt;query($gh-&gt;issue-&gt;next_url);
      ## OR ##
      push @issues, $gh-&gt;issue-&gt;next_page;
  }
</pre>
<p><i>Iterating over individual items: next_xxx and close_xxx</i></p>
<p>The queries which can return paginated results can also be evaluated one by one, like this:</p>

<pre>  while (my $issue = $gh-&gt;issue-&gt;next_repos_issue( @args )) {
    # do something with $issue
  }
</pre>
<p>The arguments to next_repos_issue are the same as for repos_issues, and is also applicable to all other interfaces which offer a next_xxx method. All available next_xxx methods are listed in the documentation of the corresponding modules, see the list below.</p>
<p>If you loop over the next_xxx interfaces, new API calls will be performed automatically, but only when needed to fetch more items. An undefined return value means there are no more items.</p>
<p>To start over with the first item, you need to close the iteration. Every next_xxx method has a corresponding close_xxx method which must be called with exactly the same parameters as the next_xxx method to take effect:</p>

<pre>  $gh-&gt;issue-&gt;close_repos_issue(@args);
</pre>
<p>If you use Net::GitHub::V3 in a command line program, there is no need to call the close_xxx methods at all. As soon as the Net::GitHub::V3 object $gh goes out of scope, everything is neatly cleaned up.</p>
<p>However, if you have a long-lived Net::GitHub::V3 object, e.g. in a persistent service process which provides an own interface to its users and talks to GitHub under the hood, then it is advisable to close the iterations when you're done with them.</p>
<p>For brevity and because they usually are not needed, the close_xxx methods are not listed with their modules. It is guaranteed that <i>every</i> next_xxx method has a corresponding close_xxx method.</p>
<p><i>Alternate iterator over individual items:</i></p>
<p>If next_xxx and close_xxx methods are not available for your pagination method you can use a generic iterator using the &quot;iterate&quot; helper.</p>

<pre>    $gh-&gt;issues-&gt;iterate( 'repos_issues', [ @args ], sub {
        my $issue = shift;
        ... # do something with $issue
        return 1; # if you want to continue iterating
        return;   # when you want to interrupt the iteration process
    } );
</pre>
<p><i>ua</i></p>
<p>To set the proxy for ua, you can do something like following</p>

<pre>    $gh-&gt;ua-&gt;proxy('https', 'socks://127.0.0.1:9050');
</pre>
<p>$gh-&gt;ua is an instance of LWP::UserAgent</p> <h3>METHODS</h3>
<p><i>query($method, </i><i>$url</i><i>, </i><i>$data</i><i>)</i></p>

<pre>    my $data = $gh-&gt;query('/user');
    $gh-&gt;query('PATCH', '/user', $data);
    $gh-&gt;query('DELETE', '/user/emails', [ 'myemail@somewhere.com' ]);
</pre>
<p>query API directly</p>
<p><i>next_page</i></p>
<p>When the results have been paginated, &quot;next_page&quot; is sugar for the common case of iterating through all the pages in order. It simply calls &quot;query&quot; with the &quot;next_url&quot;.</p>
<p><i>set_default_user_repo</i></p>

<pre>    $gh-&gt;set_default_user_repo('fayland', 'perl-net-github'); # take effects for all $gh-&gt;
    $gh-&gt;repos-&gt;set_default_user_repo('fayland', 'perl-net-github'); # take effects on $gh-&gt;repos
</pre>
<p><b>To ease the keyboard, we provided two ways to call any method which starts with :user/:repo</b></p>
<p>1. SET user/repos before call methods below</p>

<pre>    $gh-&gt;set_default_user_repo('fayland', 'perl-net-github');
    my @contributors = $gh-&gt;repos-&gt;contributors;
</pre>
<p>2. If it is just for once, we can pass :user, :repo before any arguments</p>

<pre>    my @contributors = $repos-&gt;contributors($user, $repo);
</pre> <h3>MODULES</h3>
<p><i>user</i></p>

<pre>    my $user = $gh-&gt;user-&gt;show('nothingmuch');
    $gh-&gt;user-&gt;update( bio =&gt; 'Just Another Perl Programmer' );
</pre>
<p>Net::GitHub::V3::Users</p>
<p><i>repos</i></p>

<pre>    my @repos = $gh-&gt;repos-&gt;list;
    my $rp = $gh-&gt;repos-&gt;create( {
        &quot;name&quot; =&gt; &quot;Hello-World&quot;,
        &quot;description&quot; =&gt; &quot;This is your first repo&quot;,
        &quot;homepage&quot; =&gt; &quot;https://github.com&quot;
    } );
</pre>
<p>Net::GitHub::V3::Repos</p>
<p><i>issue</i></p>

<pre>    my @issues = $gh-&gt;issue-&gt;issues();
    my $issue  = $gh-&gt;issue-&gt;issue($issue_number);
</pre>
<p>Net::GitHub::V3::Issues</p>
<p><i>pull_request</i></p>

<pre>    my @pulls = $gh-&gt;pull_request-&gt;pulls();
</pre>
<p>Net::GitHub::V3::PullRequests</p>
<p><i>org</i></p>

<pre>    my @orgs   = $gh-&gt;org-&gt;orgs;
</pre>
<p>Net::GitHub::V3::Orgs</p>
<p><i>git_data</i></p>
<p>Net::GitHub::V3::GitData</p>
<p><i>gist</i></p>
<p>Net::GitHub::V3::Gists</p>
<p><i>oauth</i></p>
<p>Net::GitHub::V3::OAuth</p>
<p><i>event</i></p>
<p>Net::GitHub::V3::Events</p>
<p><i>search</i></p>
<p>Net::GitHub::V3::Search</p> <h2>SEE ALSO</h2>
<p>Pithub</p> <h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>
