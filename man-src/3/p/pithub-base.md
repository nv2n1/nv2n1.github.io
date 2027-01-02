---
title: "Pithub::Base(3)"
name: "pithub-base"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pithub-base/"
description: "Pithub::Base – Github v3 base class for all Pithub modules"
---

<p>Pithub::Base – Github v3 base class for all Pithub modules</p> <h2>VERSION</h2>
<p>version 0.01043</p> <h2>DESCRIPTION</h2>
<p>All Pithub modules inherit from Pithub::Base, even Pithub itself. So all attributes listed here can either be set in the constructor or via the setter on the objects.</p>
<p>If any attribute is set on a Pithub object it gets automatically set on objects that get created by a method call on the Pithub object. This is very convenient for attributes like the &quot;token&quot; or the &quot;user&quot; and &quot;repo&quot; attributes.</p>
<p>The &quot;user&quot; and &quot;repo&quot; attributes are special: They get even set on method calls that require <b>both</b> of them. This is to reduce verbosity, especially if you want to do a lot of things on the same repo. This also works for other objects: If you create an object of Pithub::Repos where you set the &quot;user&quot; and &quot;repo&quot; attribute in the constructor, this will also be set once you get to the Pithub::Repos::Keys object via the &quot;keys&quot; method.</p>
<p>Attributes passed along from the parent can be changed in the method call.</p>

<pre>    my $p = Pithub-&gt;new( per_page =&gt; 50 );
    my $r1 = $p-&gt;repos;                         # $r-&gt;per_page == 50
    my $r2 = $p-&gt;repos( per_page =&gt; 100 );      # $r-&gt;per_page == 100
</pre>
<p>Examples:</p>

<pre>    # just to demonstrate the &quot;magic&quot;
    print Pithub-&gt;new( user =&gt; 'plu' )-&gt;repos-&gt;user;          # plu
    print Pithub::Repos-&gt;new( user =&gt; 'plu' )-&gt;keys-&gt;user;    # plu
    # and now some real use cases
    my $p = Pithub-&gt;new( user =&gt; 'plu', repo =&gt; 'Pithub' );
    my $r = $p-&gt;repos;
    print $r-&gt;user;    # plu
    print $r-&gt;repo;    # pithub
    # usually you would do
    print $r-&gt;get( user =&gt; 'plu', repo =&gt; 'Pithub' )-&gt;content-&gt;{html_url};
    # but since user + repo has been set already
    print $r-&gt;get-&gt;content-&gt;{html_url};
    # of course parameters to the method take precedence
    print $r-&gt;get( user =&gt; 'miyagawa', repo =&gt; 'Plack' )-&gt;content-&gt;{html_url};
    # it even works on other objects
    my $repo = Pithub::Repos-&gt;new( user =&gt; 'plu', repo =&gt; 'Pithub' );
    print $repo-&gt;watching-&gt;list-&gt;first-&gt;{login};
</pre> <h2>ATTRIBUTES</h2> <h3>auto_pagination</h3>
<p>Off by default.</p>
<p>See also: &quot;auto_pagination&quot; in Pithub::Result.</p> <h3>api_uri</h3>
<p>Defaults to &lt;https://api.github.com&gt;. For GitHub Enterprise, you'll likely need an URL like &lt;https://github.yourdomain.com/api/v3/&gt;.</p>
<p>Examples:</p>

<pre>    my $users = Pithub::Users-&gt;new( api_uri =&gt; 'https://api-foo.github.com' );
    # ... is the same as ...
    my $users = Pithub::Users-&gt;new;
    $users-&gt;api_uri('https://api-foo.github.com');
</pre> <h3>jsonp_callback</h3>
<p>If you want to use the response directly in JavaScript for example, Github supports setting a JSONP callback parameter.</p>
<p>See also: &lt;http://developer.github.com/v3/#json-p-callbacks&gt;.</p>
<p>Examples:</p>

<pre>    my $p = Pithub-&gt;new( jsonp_callback =&gt; 'loadGithubData' );
    my $result = $p-&gt;users-&gt;get( user =&gt; 'plu' );
    print $result-&gt;raw_content;
</pre>
<p>The result will look like this:</p>

<pre>    loadGithubData({
        &quot;meta&quot;: {
            &quot;status&quot;: 200,
            &quot;X-RateLimit-Limit&quot;: &quot;5000&quot;,
            &quot;X-RateLimit-Remaining&quot;: &quot;4661&quot;
        },
        &quot;data&quot;: {
            &quot;type&quot;: &quot;User&quot;,
            &quot;location&quot;: &quot;Dubai&quot;,
            &quot;url&quot;: &quot;https://api.github.com/users/plu&quot;,
            &quot;login&quot;: &quot;plu&quot;,
            &quot;name&quot;: &quot;Johannes Plunien&quot;,
            ...
        }
    })
</pre>
<p><b>Be careful:</b> The content method will try to decode the JSON into a Perl data structure. This is not possible if the &quot;jsonp_callback&quot; is set:</p>

<pre>    # calling this ...
    print $result-&gt;content;
    # ... will throw an exception like this ...
    Runtime error: malformed JSON string, neither array, object, number, string or atom,
    at character offset 0 (before &quot;loadGithubData( ...
</pre>
<p>There are two helper methods:</p>
<ul> <li><b>clear_jsonp_callback</b>: reset the jsonp_callback attribute</li> <li><b>has_jsonp_callback</b>: check if the jsonp_callback attribute is set</li>
</ul> <h3>per_page</h3>
<p>Controls how many items are fetched per API call, aka &quot;page&quot;. See also: &lt;http://developer.github.com/v3/#pagination&gt; and &quot;auto_pagination&quot;.</p>
<p>To minimize the number of API calls to get a complete listing, this defaults to the maximum allowed by Github, which is currently 100. This may change in the future if Github changes their maximum.</p>
<p>Examples:</p>

<pre>    my $users = Pithub::Users-&gt;new( per_page =&gt; 30 );
    # ... is the same as ...
    my $users = Pithub::Users-&gt;new;
    $users-&gt;per_page(30);
</pre>
<p>There are two helper methods:</p>
<ul> <li><b>clear_per_page</b>: reset the per_page attribute</li> <li><b>has_per_page</b>: check if the per_page attribute is set</li>
</ul> <h3>prepare_request</h3>
<p>This is a CodeRef and can be used to modify the HTTP::Request object on a global basis, before it's being sent to the Github API. It's useful for setting MIME types for example. See also: &lt;http://developer.github.com/v3/mimes/&gt;. This is the right way to go if you want to modify the HTTP request of <b>all</b> API calls. If you just want to change a few, consider sending the &quot;prepare_request&quot; parameter on any method call.</p>
<p>Let's use this example from the Github docs:</p>
<p><b>Html</b></p>
<p>&quot;application/vnd.github-issue.html+json&quot;</p>
<p>Return html rendered from the body's markdown. Response will include body_html.</p>
<p>Examples:</p>

<pre>    my $p = Pithub::Issues-&gt;new(
        prepare_request =&gt; sub {
            my ($request) = @_;
            $request-&gt;header( Accept =&gt; 'application/vnd.github-issue.html+json' );
        }
    );
    my $result = $p-&gt;get(
        user     =&gt; 'miyagawa',
        repo     =&gt; 'Plack',
        issue_id =&gt; 209,
    );
    print $result-&gt;content-&gt;{body_html};
</pre>
<p>Please compare to the solution where you set the custom HTTP header on the method call, instead globally on the object:</p>

<pre>    my $p = Pithub::Issues-&gt;new;
    my $result = $p-&gt;get(
        user     =&gt; 'miyagawa',
        repo     =&gt; 'Plack',
        issue_id =&gt; 209,
        options  =&gt; {
            prepare_request =&gt; sub {
                my ($request) = @_;
                $request-&gt;header( Accept =&gt; 'application/vnd.github-issue.html+json' );
            },
        }
    );
    print $result-&gt;content-&gt;{body_html};
</pre> <h3>repo</h3>
<p>This can be set as a default repo to use for API calls that require the repo parameter to be set. There are many of them and it can get kind of verbose to include the repo and the user for all of the calls, especially if you want to do many operations on the same user/repo.</p>
<p>Examples:</p>

<pre>    my $c = Pithub::Repos::Collaborators-&gt;new( repo =&gt; 'Pithub' );
    my $result = $c-&gt;list( user =&gt; 'plu' );
</pre>
<p>There are two helper methods:</p>
<ul> <li><b>clear_repo</b>: reset the repo attribute</li> <li><b>has_repo</b>: check if the repo attribute is set</li>
</ul> <h3>token</h3>
<p>If the OAuth token is set, Pithub will sent it via an HTTP header on each API request. Currently the basic authentication method is not supported.</p>
<p>See also: &lt;http://developer.github.com/v3/oauth/&gt;</p> <h3>ua</h3>
<p>By default a LWP::UserAgent object, but it can be anything that implements the same interface. For example, you could also use WWW::Mechanize::Cached to cache requests on disk, so that subsequent runs of your app can run faster and be less likely to exceed rate limits.</p> <h3>user</h3>
<p>This can be set as a default user to use for API calls that require the user parameter to be set.</p>
<p>Examples:</p>

<pre>    my $c = Pithub::Repos::Collaborators-&gt;new( user =&gt; 'plu' );
    my $result = $c-&gt;list( repo =&gt; 'Pithub' );
</pre>
<p>There are two helper methods:</p>
<ul> <li><b>clear_user</b>: reset the user attribute</li> <li><b>has_user</b>: check if the user attribute is set</li>
</ul>
<p>It might make sense to use this together with the repo attribute:</p>

<pre>    my $c = Pithub::Repos::Commits-&gt;new( user =&gt; 'plu', repo =&gt; 'Pithub' );
    my $result = $c-&gt;list;
    my $result = $c-&gt;list_comments;
    my $result = $c-&gt;get('6b6127383666e8ecb41ec20a669e4f0552772363');
</pre> <h3>utf8</h3>
<p>This can set utf8 flag.</p>
<p>Examples:</p>

<pre>    my $p = Pithub-&gt;new(utf8 =&gt; 0); # disable utf8 en/decoding
    my $p = Pithub-&gt;new(utf8 =&gt; 1); # enable utf8 en/decoding (default)
</pre> <h2>METHODS</h2> <h3>request</h3>
<p>This method is the central point: All Pithub are using this method for making requests to the Github. If Github adds a new API call that is not yet supported, this method can be used directly. It accepts an hash with following keys:</p>
<dl> 
<dt>•</dt> 
<dd><b>method</b>: mandatory string, one of the following:</dd>
</dl> <ul> <li>DELETE</li> <li>GET</li> <li>PATCH</li> <li>POST</li> <li>PUT</li>
</ul> 
<ul> <li><b>path</b>: mandatory string of the relative path used for making the API call.</li> <li><b>data</b>: optional data reference, usually a reference to an array or hash. It must be possible to serialize this using JSON. This will be the HTTP request body.</li> <li><b>options</b>: optional hash reference to set additional options on the request. So far &quot;prepare_request&quot; is supported. See more about that in the examples below. So this can be used on <b>every</b> method which maps directly to an API call.</li> <li><b>params</b>: optional hash reference to set additional &quot;GET&quot; parameters. This could be achieved using the &quot;prepare_request&quot; in the &quot;options&quot; hashref as well, but this is shorter. It's being used in list method of Pithub::Issues for example.</li>
</ul>
<p>Usually you should not end up using this method at all. It's only available if Pithub is missing anything from the Github v3 API. Though here are some examples how to use it:</p>
<ul> <li>Same as &quot;list&quot; in Pithub::Issues:  <pre>    my $p      = Pithub-&gt;new;
    my $result = $p-&gt;request(
        method =&gt; 'GET',
        path   =&gt; '/repos/plu/Pithub/issues',
        params =&gt; {
            state     =&gt; 'closed',
            direction =&gt; 'asc',
        }
    );
    </pre> </li> <li>Same as &quot;get&quot; in Pithub::Users:  <pre>    my $p = Pithub-&gt;new;
    my $result = $p-&gt;request(
        method =&gt; 'GET',
        path   =&gt; '/users/plu',
    );
    </pre> </li> <li>Same as &quot;create&quot; in Pithub::Gists:  <pre>    my $p      = Pithub-&gt;new;
    my $method = 'POST';
    my $path   = '/gists';
    my $data   = {
        description =&gt; 'the description for this gist',
        public      =&gt; 1,
        files       =&gt; { 'file1.txt' =&gt; { content =&gt; 'String file content' } }
    };
    my $result = $p-&gt;request(
        method =&gt; $method,
        path   =&gt; $path,
        data   =&gt; $data,
    );
    </pre> </li> <li>Same as &quot;get&quot; in Pithub::GitData::Trees:  <pre>    my $p       = Pithub-&gt;new;
    my $method  = 'GET';
    my $path    = '/repos/miyagawa/Plack/issues/209';
    my $data    = undef;
    my $options = {
        prepare_request =&gt; sub {
            my ($request) = @_;
            $request-&gt;header( Accept =&gt; 'application/vnd.github-issue.html+json' );
        },
    };
    my $result = $p-&gt;request(
        method  =&gt; $method,
        path    =&gt; $path,
        data    =&gt; $data,
        options =&gt; $options,
    );
    </pre> </li>
</ul>
<p>This method always returns a Pithub::Result object.</p> <h3>has_token (?$request)</h3>
<p>This method checks if a token has been specified, or if not, and a request object is passed, then it looks for an Authorization header in the request.</p> <h3>rate_limit</h3>
<p>Query the rate limit for the current object and authentication method.</p> <h2>AUTHOR</h2>
<p>Johannes Plunien &lt;plu@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Johannes Plunien.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
