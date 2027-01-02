---
title: "Pithub(3)"
name: "pithub"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub/"
description: "Pithub – Github v3 API"
---

<p>Pithub – Github v3 API</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pithub ();
    my $p = Pithub-&gt;new;
    # my $p = Pithub-&gt;new(utf8 =&gt; 0); # enable compatibility options for version 0.01029 or lower
    my $repo = $p-&gt;repos-&gt;get( user =&gt; 'plu', repo =&gt; 'Pithub' );
    # $repo-&gt;content is either an arrayref or an hashref
    # depending on the API call that has been made
    printf "%s\n", $repo-&gt;content-&gt;{html_url};     # prints https://github.com/plu/Pithub
    printf "%s\n", $repo-&gt;content-&gt;{clone_url};    # prints https://github.com/plu/Pithub.git
    # if the result is an arrayref, you can use the result iterator
    my $repos = $p-&gt;repos-&gt;list( user =&gt; 'plu' );
    while ( my $row = $repos-&gt;next ) {
        printf "%s\n", $row-&gt;{name};
    }
    # Connect to your local GitHub Enterprise instance
    my $ghe_p = Pithub-&gt;new(
        api_uri =&gt; 'https://github.yourdomain.com/api/v3/'
    );
    # No need to provide user/repo to each module:
    my $pit = Pithub-&gt;new(
      user  =&gt; 'plu',
      repo  =&gt; 'pithub',
      token =&gt; 'my_oauth_token',
    );
    $pit-&gt;repos-&gt;get;
    $pit-&gt;repos-&gt;commits-&gt;list;
    # Use a caching UserAgent
    use CHI                    ();
    use Pithub::Repos          ();
    use WWW::Mechanize::Cached ();
    my $cache = CHI-&gt;new(
        driver   =&gt; 'File',
        root_dir =&gt; '/tmp/pithub-example'
    );
    my $mech = WWW::Mechanize::Cached-&gt;new( cache =&gt; $cache );
    my $cached_pithub = Pithub::Repos-&gt;new(
        auto_pagination =&gt; 1,
        per_page        =&gt; 100,
        ua              =&gt; $mech,
    );</code></pre><h2>DESCRIPTION</h2>
<p>Pithub (<b>P</b>erl + G<b>ithub</b>) provides a set of modules to access the Github v3 API &lt;http://developer.github.com/v3/&gt; in an object oriented way. There is also Net::GitHub which does the same for all the versions (v1, v2, v3) of the Github API. Pithub supports all API calls so far, but only for v3.</p> <h2>ATTRIBUTES</h2> <h3>search_api</h3>
<pre>    my $p = Pithub-&gt;new({ search_api =&gt; 'v3' });
    my $search = $p-&gt;search; # $search-&gt;isa('Pithub::SearchV3');
</pre>
<p>This attribute allows the default for the API to use for searches to be specified. The two accepted values are &quot;v3&quot; and &quot;legacy&quot;. For compatibility reasons the default is &quot;legacy&quot;.</p> <h2>METHODS</h2> <h3>events</h3>
<p>Provides access to Pithub::Events.</p> <h3>gists</h3>
<p>Provides access to Pithub::Gists.</p> <h3>git_data</h3>
<p>Provides access to Pithub::GitData.</p> <h3>issues</h3>
<p>Provides access to Pithub::Issues.</p> <h3>markdown</h3>
<p>Provides access to Pithub::Markdown.</p> <h3>orgs</h3>
<p>Provides access to Pithub::Orgs.</p> <h3>pull_requests</h3>
<p>Provides access to Pithub::PullRequests.</p> <h3>repos</h3>
<p>Provides access to Pithub::Repos.</p> <h3>search</h3>
<pre>  my $legacy_search  = $p-&gt;search(search_api =&gt; 'legacy');
  my $v3_search      = $p-&gt;search(search_api =&gt; 'v3');
  my $default_search = $p-&gt;search;
</pre>
<p>Provides access to Pithub::Search and Pithub::SearchV3. When no &quot;search_api&quot; option is given, the value provided by the &quot;search_api&quot; attribute is used.</p> <h3>users</h3>
<p>Provides access to Pithub::Users.</p> <h2>DOCUMENTATION</h2>
<p>Quite a lot of the Pithub documentation has been taken directly from the great API documentation at Github &lt;http://developer.github.com/v3/&gt;. Please also read the documentation there, since it might be more complete and more up-to-date.</p>
<p>Pithub::Base contains documentation for attributes inherited by all Pithub modules.</p> <h2>WARNING</h2>
<p>Pithub as well as the Github v3 API &lt;http://developer.github.com/v3/&gt; are still under development. So there might be things broken on both sides. Besides that it's possible that the API will change. This applies to Pithub itself as well as the Github v3 API &lt;http://developer.github.com/v3/&gt;.</p> <h2>CONTRIBUTE</h2>
<p>This module is hosted on Github &lt;https://github.com/plu/Pithub&gt;, so feel free to fork it and send pull requests. There are two different kinds of test suites, one is just checking the HTTP requests that are created by the method calls, without actually sending them. The second one is sending real requests to the Github API. If you want to contribute to this project, I highly recommend to run the live tests on a test account, because it will generate a lot of activity.</p> <h2>MODULES</h2>
<p>There are different ways of using the Pithub library. You can either use the main module Pithub to get access to all other modules, like Pithub::Repos for example. Or you can use Pithub::Repos directly and create an instance of it. All modules accept the same attributes, either in the constructor or later by calling the setters.</p>
<p>Besides that there are other modules involved. Every method call which maps directly to a Github API call returns a Pithub::Result object. This contains everything interesting about the response returned from the API call.</p>
<p>Pithub::Base might be interesting for two reasons:</p>
<ul> <li>The list of attributes which all modules accept.</li> <li>The request method: In case Github adds a new API call which is not supported yet by Pithub the request method can be used directly to perform this new API call, there's some documentation on how to use it.</li>
</ul> <ul> <li>Pithub::Events <p>See also: &lt;http://developer.github.com/v3/events/&gt;</p>  <pre>    my $events = Pithub-&gt;new-&gt;events;
    my $events = Pithub::Events-&gt;new;
    </pre> </li> <li>Pithub::Gists <p>See also: &lt;http://developer.github.com/v3/gists/&gt;</p>  <pre>    my $gists = Pithub-&gt;new-&gt;gists;
    my $gists = Pithub::Gists-&gt;new;
    </pre> </li>
</ul> <dl> 
<dt>•</dt> 
<dd>Pithub::Gists::Comments <p>See also: &lt;http://developer.github.com/v3/gists/comments/&gt;</p>  <pre>    my $comments = Pithub-&gt;new-&gt;gists-&gt;comments;
    my $comments = Pithub::Gists-&gt;new-&gt;comments;
    my $comments = Pithub::Gists::Comments-&gt;new;
    </pre> </dd>
</dl>  <dl> 
<dt>•</dt> 
<dd>Pithub::GitData <p>See also: &lt;http://developer.github.com/v3/git/&gt;</p>  <pre>    my $git_data = Pithub-&gt;new-&gt;git_data;
    my $git_data = Pithub::GitData-&gt;new;
    </pre> </dd>
</dl> <ul> <li>Pithub::GitData::Blobs <p>See also: &lt;http://developer.github.com/v3/git/blobs/&gt;</p>  <pre>    my $blobs = Pithub-&gt;new-&gt;git_data-&gt;blobs;
    my $blobs = Pithub::GitData-&gt;new-&gt;blobs;
    my $blobs = Pithub::GitData::Blobs-&gt;new;
    </pre> </li> <li>Pithub::GitData::Commits <p>See also: &lt;http://developer.github.com/v3/git/commits/&gt;</p>  <pre>    my $commits = Pithub-&gt;new-&gt;git_data-&gt;commits;
    my $commits = Pithub::GitData-&gt;new-&gt;commits;
    my $commits = Pithub::GitData::Commits-&gt;new;
    </pre> </li> <li>Pithub::GitData::References <p>See also: &lt;http://developer.github.com/v3/git/refs/&gt;</p>  <pre>    my $references = Pithub-&gt;new-&gt;git_data-&gt;references;
    my $references = Pithub::GitData-&gt;new-&gt;references;
    my $references = Pithub::GitData::References-&gt;new;
    </pre> </li> <li>Pithub::GitData::Tags <p>See also: &lt;http://developer.github.com/v3/git/tags/&gt;</p>  <pre>    my $tags = Pithub-&gt;new-&gt;git_data-&gt;tags;
    my $tags = Pithub::GitData-&gt;new-&gt;tags;
    my $tags = Pithub::GitData::Tags-&gt;new;
    </pre> </li> <li>Pithub::GitData::Trees <p>See also: &lt;http://developer.github.com/v3/git/trees/&gt;</p>  <pre>    my $trees = Pithub-&gt;new-&gt;git_data-&gt;trees;
    my $trees = Pithub::GitData-&gt;new-&gt;trees;
    my $trees = Pithub::GitData::Trees-&gt;new;
    </pre> </li>
</ul>  <dl> 
<dt>•</dt> 
<dd>Pithub::Issues <p>See also: &lt;http://developer.github.com/v3/issues/&gt;</p>  <pre>    my $issues = Pithub-&gt;new-&gt;issues;
    my $issues = Pithub::Issues-&gt;new;
    </pre> </dd>
</dl> <ul> <li>Pithub::Issues::Assignees <p>See also: &lt;http://developer.github.com/v3/issues/assignees/&gt;</p>  <pre>    my $assignees = Pithub-&gt;new-&gt;issues-&gt;assignees;
    my $assignees = Pithub::Issues-&gt;new-&gt;assignees;
    my $assignees = Pithub::Issues::Assignees-&gt;new;
    </pre> </li> <li>Pithub::Issues::Comments <p>See also: &lt;http://developer.github.com/v3/issues/comments/&gt;</p>  <pre>    my $comments = Pithub-&gt;new-&gt;issues-&gt;comments;
    my $comments = Pithub::Issues-&gt;new-&gt;comments;
    my $comments = Pithub::Issues::Comments-&gt;new;
    </pre> </li> <li>Pithub::Issues::Events <p>See also: &lt;http://developer.github.com/v3/issues/events/&gt;</p>  <pre>    my $events = Pithub-&gt;new-&gt;issues-&gt;events;
    my $events = Pithub::Issues-&gt;new-&gt;events;
    my $events = Pithub::Issues::Events-&gt;new;
    </pre> </li> <li>Pithub::Issues::Labels <p>See also: &lt;http://developer.github.com/v3/issues/labels/&gt;</p>  <pre>    my $labels = Pithub-&gt;new-&gt;issues-&gt;labels;
    my $labels = Pithub::Issues-&gt;new-&gt;labels;
    my $labels = Pithub::Issues::Labels-&gt;new;
    </pre> </li> <li>Pithub::Issues::Milestones <p>See also: &lt;http://developer.github.com/v3/issues/milestones/&gt;</p>  <pre>    my $milestones = Pithub-&gt;new-&gt;issues-&gt;milestones;
    my $milestones = Pithub::Issues-&gt;new-&gt;milestones;
    my $milestones = Pithub::Issues::Milestones-&gt;new;
    </pre> </li>
</ul>  <dl> 
<dt>•</dt> 
<dd>Pithub::Orgs <p>See also: &lt;http://developer.github.com/v3/orgs/&gt;</p>  <pre>    my $orgs = Pithub-&gt;new-&gt;orgs;
    my $orgs = Pithub::Orgs-&gt;new;
    </pre> </dd>
</dl> <ul> <li>Pithub::Orgs::Members <p>See also: &lt;http://developer.github.com/v3/orgs/members/&gt;</p>  <pre>    my $members = Pithub-&gt;new-&gt;orgs-&gt;members;
    my $members = Pithub::Orgs-&gt;new-&gt;members;
    my $members = Pithub::Orgs::Members-&gt;new;
    </pre> </li> <li>Pithub::Orgs::Teams <p>See also: &lt;http://developer.github.com/v3/orgs/teams/&gt;</p>  <pre>    my $teams = Pithub-&gt;new-&gt;orgs-&gt;teams;
    my $teams = Pithub::Orgs-&gt;new-&gt;teams;
    my $teams = Pithub::Orgs::Teams-&gt;new;
    </pre> </li>
</ul>  <dl> 
<dt>•</dt> 
<dd>Pithub::PullRequests <p>See also: &lt;http://developer.github.com/v3/pulls/&gt;</p>  <pre>    my $pull_requests = Pithub-&gt;new-&gt;pull_requests;
    my $pull_requests = Pithub::PullRequests-&gt;new;
    </pre> </dd>
</dl> <ul> <li>Pithub::PullRequests::Comments <p>See also: &lt;http://developer.github.com/v3/pulls/comments/&gt;</p>  <pre>    my $comments = Pithub-&gt;new-&gt;pull_requests-&gt;comments;
    my $comments = Pithub::PullRequests-&gt;new-&gt;comments;
    my $comments = Pithub::PullRequests::Comments-&gt;new;
    </pre> </li> <li>Pithub::PullRequests::Reviewers <p>See also: &lt;https://docs.github.com/en/rest/reference/pulls#review-requests&gt;</p>  <pre>    my $reviewers = Pithub-&gt;new-&gt;pull_requests-&gt;reviewers;
    my $reviewers = Pithub::PullRequests-&gt;new-&gt;reviewers;
    my $reviewers = Pithub::PullRequests::Reviewers-&gt;new;
    </pre> </li>
</ul>  <dl> 
<dt>•</dt> 
<dd>Pithub::Repos <p>See also: &lt;http://developer.github.com/v3/repos/&gt;</p>  <pre>    my $repos = Pithub-&gt;new-&gt;repos;
    my $repos = Pithub::Repos-&gt;new;
    </pre> </dd>
</dl> <ul> <li>Pithub::Repos::Collaborators <p>See also: &lt;http://developer.github.com/v3/repos/collaborators/&gt;</p>  <pre>    my $collaborators = Pithub-&gt;new-&gt;repos-&gt;collaborators;
    my $collaborators = Pithub::Repos-&gt;new-&gt;collaborators;
    my $collaborators = Pithub::Repos::Collaborators-&gt;new;
    </pre> </li> <li>Pithub::Repos::Commits <p>See also: &lt;http://developer.github.com/v3/repos/commits/&gt;</p>  <pre>    my $commits = Pithub-&gt;new-&gt;repos-&gt;commits;
    my $commits = Pithub::Repos-&gt;new-&gt;commits;
    my $commits = Pithub::Repos::Commits-&gt;new;
    </pre> </li> <li>Pithub::Repos::Contents <p>See also: &lt;http://developer.github.com/v3/repos/contents/&gt;</p>  <pre>    my $contents = Pithub-&gt;new-&gt;repos-&gt;contents;
    my $contents = Pithub::Repos-&gt;new-&gt;contents;
    my $contents = Pithub::Repos::Contents-&gt;new;
    </pre> </li> <li>Pithub::Repos::Downloads <p>Github says: The Downloads API (described below) was deprecated on December 11, 2012. It will be removed at a future date. We recommend using Pithub::Repos::Releases instead.</p> <p>See also: &lt;http://developer.github.com/v3/repos/downloads/&gt;</p>  <pre>    my $downloads = Pithub-&gt;new-&gt;repos-&gt;downloads;
    my $downloads = Pithub::Repos-&gt;new-&gt;downloads;
    my $downloads = Pithub::Repos::Downloads-&gt;new;
    </pre> </li> <li>Pithub::Repos::Forks <p>See also: &lt;http://developer.github.com/v3/repos/forks/&gt;</p>  <pre>    my $forks = Pithub-&gt;new-&gt;repos-&gt;forks;
    my $forks = Pithub::Repos-&gt;new-&gt;forks;
    my $forks = Pithub::Repos::Forks-&gt;new;
    </pre> </li> <li>Pithub::Repos::Keys <p>See also: &lt;http://developer.github.com/v3/repos/keys/&gt;</p>  <pre>    my $keys = Pithub-&gt;new-&gt;repos-&gt;keys;
    my $keys = Pithub::Repos-&gt;new-&gt;keys;
    my $keys = Pithub::Repos::Keys-&gt;new;
    </pre> </li> <li>Pithub::Repos::Releases <p>See also: &lt;http://developer.github.com/v3/repos/releases/&gt;</p>  <pre>    my $releases = Pithub-&gt;new-&gt;repos-&gt;releases;
    my $releases = Pithub::Repos-&gt;new-&gt;releases;
    my $releases = Pithub::Repos::Releases-&gt;new;
    </pre> <p>Note that Pithub::Repos::Releases requires Boolean values for some calls. See Pithub::Repos::Releases for details.</p> </li>
</ul> <dl> 
<dt>•</dt> 
<dd>Pithub::Repos::Releases::Assets <p>See also: &lt;http://developer.github.com/v3/repos/releases/&gt;</p>  <pre>    my $assets = Pithub-&gt;new-&gt;repos-&gt;releases-&gt;assets;
    my $assets = Pithub::Repos-&gt;new-&gt;releases-&gt;assets;
    my $assets = Pithub::Repos::Releases-&gt;new-&gt;assets;
    my $assets = Pithub::Repos::Releases::Assets-&gt;new;
    </pre> </dd>
</dl> 
<ul> <li>Pithub::Repos::Stats <p>See also: &lt;http://developer.github.com/v3/repos/statistics/&gt;</p>  <pre>    my $watching = Pithub-&gt;new-&gt;repos-&gt;stats;
    my $watching = Pithub::Repos-&gt;new-&gt;stats;
    my $watching = Pithub::Repos::Stats-&gt;new;
    </pre> </li> <li>Pithub::Repos::Statuses <p>See also: &lt;http://developer.github.com/v3/repos/statuses/&gt;</p>  <pre>    my $watching = Pithub-&gt;new-&gt;repos-&gt;statuses;
    my $watching = Pithub::Repos-&gt;new-&gt;statuses;
    my $watching = Pithub::Repos::Statuses-&gt;new;
    </pre> </li> <li>Pithub::Repos::Watching <p>See also: &lt;http://developer.github.com/v3/repos/watching/&gt;</p>  <pre>    my $watching = Pithub-&gt;new-&gt;repos-&gt;watching;
    my $watching = Pithub::Repos-&gt;new-&gt;watching;
    my $watching = Pithub::Repos::Watching-&gt;new;
    </pre> </li>
</ul>  <dl> 
<dt>•</dt> 
<dd>Pithub::Users <p>See also: &lt;http://developer.github.com/v3/users/&gt;</p>  <pre>    my $users = Pithub-&gt;new-&gt;users;
    my $users = Pithub::Users-&gt;new;
    </pre> </dd>
</dl> <ul> <li>Pithub::Users::Emails <p>See also: &lt;http://developer.github.com/v3/users/emails/&gt;</p>  <pre>    my $emails = Pithub-&gt;new-&gt;users-&gt;emails;
    my $emails = Pithub::Users-&gt;new-&gt;emails;
    my $emails = Pithub::Users::Emails-&gt;new;
    </pre> </li> <li>Pithub::Users::Followers <p>See also: &lt;http://developer.github.com/v3/users/followers/&gt;</p>  <pre>    my $followers = Pithub-&gt;new-&gt;users-&gt;followers;
    my $followers = Pithub::Users-&gt;new-&gt;followers;
    my $followers = Pithub::Users::Followers-&gt;new;
    </pre> </li> <li>Pithub::Users::Keys <p>See also: &lt;http://developer.github.com/v3/users/keys/&gt;</p>  <pre>    my $keys = Pithub-&gt;new-&gt;users-&gt;keys;
    my $keys = Pithub::Users-&gt;new-&gt;keys;
    my $keys = Pithub::Users::Keys-&gt;new;
    </pre> </li>
</ul>   <h2>CONTRIBUTORS</h2>
<ul> <li>Andreas Marienborg</li> <li>Alessandro Ghedini</li> <li>Michael G Schwern</li>
</ul> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
