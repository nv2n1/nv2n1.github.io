---
title: "JIRA::REST(3)"
name: "jira-rest"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jira-rest/"
description: "JIRA::REST – Thin wrapper around Jira's REST API"
---

<p>JIRA::REST – Thin wrapper around Jira's REST API</p> <h2>VERSION</h2>
<p>version 0.025</p> <h2>SYNOPSIS</h2>
<pre><code>    use JIRA::REST;
    my $jira = JIRA::REST-&gt;new({
        url      =&gt; 'https://jira.example.net',
        username =&gt; 'myuser',
        password =&gt; 'mypass',
    });
    my $jira_with_session = JIRA::REST-&gt;new({
        url      =&gt; 'https://jira.example.net',
        username =&gt; 'myuser',
        password =&gt; 'mypass',
        session  =&gt; 1,
    });
    my $jira_with_pat = JIRA::REST-&gt;new({
        url =&gt; 'https://jira.example.net',
        pat =&gt; '&lt;YOUR_PAT&gt;',
    });
    my $jira_anonymous = JIRA::REST-&gt;new({
        url =&gt; 'https://jira.example.net',
        anonymous =&gt; 1,
    });
    # File a bug
    my $issue = $jira-&gt;POST('/issue', undef, {
        fields =&gt; {
            project   =&gt; { key =&gt; 'PRJ' },
            issuetype =&gt; { name =&gt; 'Bug' },
            summary   =&gt; 'Cannot login',
            description =&gt; 'Bla bla bla',
        },
    });
    # Get issue
    $issue = $jira-&gt;GET("/issue/TST-101");
    # Iterate on issues
    my $search = $jira-&gt;POST('/search', undef, {
        jql        =&gt; 'project = "TST" and status = "open"',
        startAt    =&gt; 0,
        maxResults =&gt; 16,
        fields     =&gt; [ qw/summary status assignee/ ],
    });
    foreach my $issue ($search-&gt;{issues}-&gt;@*) {
        print "Found issue $issue-&gt;{key}\n";
    }
    # Iterate using utility methods
    $jira-&gt;set_search_iterator({
        jql        =&gt; 'project = "TST" and status = "open"',
        maxResults =&gt; 16,
        fields     =&gt; [ qw/summary status assignee/ ],
    });
    while (my $issue = $jira-&gt;next_issue) {
        print "Found issue $issue-&gt;{key}\n";
    }
    # Attach files using an utility method
    $jira-&gt;attach_files('TST-123', '/path/to/doc.txt', 'image.png');</code></pre><h2>DESCRIPTION</h2>
<p>Jira &lt;http://www.atlassian.com/software/jira/&gt; is a proprietary bug tracking system from Atlassian.</p>
<p>This module implements a very thin wrapper around Jira's REST APIs:</p>
<ul> <li>Jira Core REST API &lt;https://docs.atlassian.com/software/jira/docs/api/REST/latest/&gt; <p>This rich API superseded the old Jira SOAP API &lt;http://docs.atlassian.com/software/jira/docs/api/rpc-jira-plugin/latest/com/atlassian/jira/rpc/soap/JiraSoapService.html&gt; which isn't supported anymore as of Jira version 7.</p> <p>The endpoints of this API have a path prefix of &quot;/rest/api/VERSION&quot;.</p> </li> <li>Jira Service Desk REST API &lt;https://docs.atlassian.com/jira-servicedesk/REST/server/&gt; <p>This API deals with the objects of the Jira Service Desk application. Its endpoints have a path prefix of &quot;/rest/servicedeskapi&quot;.</p> </li> <li>Jira Software REST API &lt;https://docs.atlassian.com/jira-software/REST/server/&gt; <p>This API deals with the objects of the Jira Software application. Its endpoints have a path prefix of &quot;/rest/agile/VERSION&quot;.</p> </li>
</ul> <h2>CONSTRUCTORS</h2> <h3>new HASHREF</h3> <h3>new URL, USERNAME, PASSWORD, REST_CLIENT_CONFIG, PROXY, SSL_VERIFY_NONE, ANONYMOUS, PAT, SESSION</h3>
<p>The default constructor can take its arguments from a single hash reference or from a list of positional parameters. The first form is preferred because it lets you specify only the arguments you need. The second form forces you to pass undefined values if you need to pass a specific value to an argument further to the right.</p>
<p>The arguments are described below with the names which must be used as the hash keys:</p>
<ul> <li><b>url</b> <p>A string or a URI object denoting the base URL of the Jira server. This is a required argument.</p> <p>The REST methods described below all accept as a first argument the endpoint's path of the specific API method to call. In general you can pass the complete path, beginning with the prefix denoting the particular API to use (&quot;/rest/api/VERSION&quot;, &quot;/rest/servicedeskapi&quot;, or &quot;/rest/agile/VERSION&quot;). However, you may specify a default API prefix by suffixing the URL with it. For example:</p>  <pre>    my $jira = JIRA::REST-&gt;new({
        url      =&gt; 'https://jira.example.net/jira/rest/api/1',
        username =&gt; 'myuser',
        password =&gt; 'mypass'
    });
    $jira-&gt;GET('/rest/api/1/issue/TST-1');
    $jira-&gt;GET('/issue/TST-1');
    </pre> <p>With this constructor call both GET methods are the same, because the second one does not specify an API prefix. This is useful if you mainly want to use a particular API or if you want to specify a particular version of an API during construction.</p> </li> <li><b>anonymous</b> <p>The boolean <b>anonymous</b> authentication argument tells the module if you want to connect to the specified Jira with no authentication. This allows you to get some information from open or public Jira servers. If enabled, no other authentication arguments below are used.</p> </li> <li><b>pat</b> <p>The <b>pat</b> authentication argument is a string representing a Personal Access Token &lt;https://confluence.atlassian.com/enterprise/using-personal-access-tokens-1026032365.html&gt; that can be used for authentication. Personal Access Tokens are available since Jira 8.14. If enabled, no other authentication arguments below are used.</p> </li> <li><b>client_id</b></li> <li><b>client_secret</b></li> <li><b>scope</b> <p>These authentication arguments are strings used to request an Access Token for a service account &lt;https://confluence.atlassian.com/enterprise/service-accounts-overview-1627095923.html&gt;&gt;</p> <p>If <b>client_id</b> is set, the other two arguments must also be set. Service Account Access Tokens are available since Jira 11.0.</p> <p>If enabled, no other authentication arguments below are used.</p> </li> <li><b>username</b></li> <li><b>password</b> <p>The <b>username</b> and <b>password</b> authentication arguments are strings representing the usual credentials of a user. They are used as the default authentication method if no other method above is defined. JIRA::REST uses Basic HTTP authentication in this case.</p> <p>If either <b>username</b> or <b>password</b> isn't defined the module looks them up in either the &quot;.netrc&quot; file or via Config::Identity (which allows &quot;gpg&quot; encrypted credentials).</p> <p>Config::Identity will look for <i>~/.jira-identity</i> or <i>~/.jira</i>. You can change the filename stub from &quot;jira&quot; to a custom stub with the &quot;JIRA_REST_IDENTITY&quot; environment variable.</p> </li> <li><b>session</b> <p>The boolean <b>session</b> argument tells the module if you want it to acquire a session cookie by making a &quot;POST /rest/auth/1/session&quot; call to login to Jira. This is particularly useful when interacting with Jira Data Center, because it can use the session cookie to maintain affinity with one of the redundant servers. Upon destruction, the object makes a &quot;DELETE /rest/auth/1/session&quot; call to logout from Jira.</p> <p>This option is used only if the <b>username</b> and <b>password</b> arguments are also used.</p> </li> <li><b>rest_client_config</b> <p>A JIRA::REST object uses a REST::Client object to make the REST invocations. This optional argument must be a hash reference that can be fed to the REST::Client constructor. Note that the &quot;url&quot; argument overwrites any value associated with the &quot;host&quot; key in this hash.</p> </li> <li><b>proxy</b> <p>To use a network proxy set this argument to the string or URI object describing the fully qualified URL (including port) to your network proxy.</p> </li> <li><b>ssl_verify_none</b> <p>Sets the &quot;SSL_verify_mode&quot; and &quot;verify_hostname ssl&quot; options on the underlying REST::Client's user agent to 0, thus disabling them. This allows access to Jira servers that have self-signed certificates that don't pass LWP::UserAgent's verification methods.</p> </li>
</ul> <h2>REST METHODS</h2>
<p>Jira's REST API documentation lists dozens of &quot;resources&quot; which can be operated via the standard HTTP requests: GET, DELETE, PUT, and POST. JIRA::REST objects implement four methods called GET, DELETE, PUT, and POST to make it easier to invoke and get results from Jira's REST endpoints.</p>
<p>All four methods need two arguments:</p>
<ul> <li>RESOURCE <p>This is the resource's 'path'. For example, in order to GET the list of all fields, you pass &quot;/rest/api/latest/field&quot;, and in order to get SLA information about an issue you pass &quot;/rest/servicedeskapi/request/$key/sla&quot;.</p> <p>If you're using a method from Jira Core REST API you may omit the prefix &quot;/rest/api/VERSION&quot;. For example, to GET the list of all fields you may pass just &quot;/field&quot;.</p> <p>This argument is required.</p> </li> <li>QUERY <p>Some resource methods require or admit parameters which are passed as a &quot;query-string&quot; appended to the resource's path. You may construct the query string and append it to the RESOURCE argument yourself, but it's easier and safer to pass the arguments in a hash. This way the query string is constructed for you and its values are properly percent-encoded &lt;http://en.wikipedia.org/wiki/Percent-encoding&gt; to avoid errors.</p> <p>This argument is optional for GET and DELETE. For PUT and POST it must be passed explicitly as &quot;undef&quot; if not needed.</p> </li>
</ul>
<p>The PUT and POST methods accept two more arguments:</p>
<ul> <li>VALUE <p>This is the &quot;entity&quot; being PUT or POSTed. It can be any value, but usually is a hash reference. The value is encoded as a JSON &lt;http://www.json.org/&gt; string using the &quot;JSON::encode&quot; method and sent with a Content-Type of &quot;application/json&quot;.</p> <p>It's usually easy to infer from the Jira REST API documentation which kind of value you should pass to each resource.</p> <p>This argument is required.</p> </li> <li>HEADERS <p>This optional argument allows you to specify extra HTTP headers that should be sent with the request. Each header is specified as a key/value pair in a hash.</p> </li>
</ul>
<p>All four methods return the value returned by the associated resource's method, as specified in the documentation, decoded according to its content type as follows:</p>
<ul> <li>application/json <p>The majority of the API's resources return JSON values. Those are decoded using the &quot;decode&quot; method of a &quot;JSON&quot; object. Most of the endpoints return hashes, which are returned as a Perl hash reference.</p> </li> <li>text/plain <p>Those values are returned as simple strings.</p> </li>
</ul>
<p>Some endpoints don't return anything. In those cases, the methods return &quot;undef&quot;. The methods croak if they get any other type of values in return.</p>
<p>In case of errors (i.e., if the underlying HTTP method return an error code different from 2xx) the methods croak with a multi-line string like this:</p>

<pre>    ERROR: &lt;CODE&gt; - &lt;MESSAGE&gt;
    &lt;CONTENT-TYPE&gt;
    &lt;CONTENT&gt;
</pre>
<p>So, in order to treat errors you must invoke the methods in an eval block or use any of the exception handling Perl modules, such as &quot;Try::Tiny&quot; and &quot;Try::Catch&quot;.</p> <h3>GET RESOURCE [, QUERY]</h3>
<p>Returns the RESOURCE as a Perl data structure.</p> <h3>DELETE RESOURCE [, QUERY]</h3>
<p>Deletes the RESOURCE.</p> <h3>PUT RESOURCE, QUERY, VALUE [, HEADERS]</h3>
<p>Creates RESOURCE based on VALUE.</p> <h3>POST RESOURCE, QUERY, VALUE [, HEADERS]</h3>
<p>Updates RESOURCE based on VALUE.</p> <h2>UTILITY METHODS</h2>
<p>This module provides a few utility methods.</p> <h3><b>rest_client</b></h3>
<p>Returns the REST::Client object used to interact with Jira. It may be useful when the Jira API isn't enough and you have to go deeper.</p> <h3><b>set_search_iterator</b> PARAMS</h3>
<p>Sets up an iterator for the search specified by the hash reference PARAMS. It must be called before calls to <b>next_issue</b>.</p>
<p>PARAMS must conform with the query parameters allowed for the &quot;/rest/api/2/search&quot; Jira REST endpoint.</p> <h3><b>next_issue</b></h3>
<p>This must be called after a call to <b>set_search_iterator</b>. Each call returns a reference to the next issue from the filter. When there are no more issues it returns undef.</p>
<p>Using the set_search_iterator/next_issue utility methods you can iterate through large sets of issues without worrying about the startAt/total/offset attributes in the response from the /search REST endpoint. These methods implement the &quot;paging&quot; algorithm needed to work with those attributes.</p> <h3><b>attach_files</b> ISSUE FILE...</h3>
<p>The &quot;/issue/KEY/attachments&quot; REST endpoint, used to attach files to issues, requires a specific content type encoding which is difficult to come up with just the &quot;REST::Client&quot; interface. This utility method offers an easier interface to attach files to issues.</p> <h2>PERL AND JIRA COMPATIBILITY POLICY</h2>
<p>Currently JIRA::REST requires Perl 5.34 and is tested on Jira Data Center 11.3.7.</p>
<p>We try to be compatible with the Perl native packages of the oldest Ubuntu LTS &lt;https://www.ubuntu.com/info/release-end-of-life&gt; Linux distribution still getting maintenance updates.</p>

<pre>  +-------------+-------------------------+------+
  | End of Life | Distro                  | Perl |
  +-------------+-------------------------+------+
  |   2027-04   | Ubuntu 22.04 (jammy)    | 5.34 |
  |   2029-04   | Ubuntu 24.04 (noble)    | 5.38 |
  |   2031-04   | Ubuntu 26.04 (resolute) | 5.40 |
  +-------------+-------------------------+------+
</pre>
<p>As for Jira, the policy is very lax. I (the author) only test JIRA::REST on the Jira Data Center installed in the company I work for, which is usually (but not always) at most one year older than the newest released version. I don't have yet an easy way to test it on different versions.</p> <h2>SEE ALSO</h2>
<ul> <li>&quot;REST::Client&quot; <p>JIRA::REST uses a REST::Client object to perform the low-level interactions.</p> </li> <li>&quot;JIRA::REST::OAuth&quot; <p>This module Sub Classes JIRA::REST providing OAuth 1.0 support.</p> </li> <li>&quot;JIRA::Client::REST&quot; <p>This is another module implementing Jira's REST API using SPORE &lt;https://github.com/SPORE/specifications/blob/master/spore_description.pod&gt;. I got a message from the author saying that he doesn't intend to keep it going.</p> </li>
</ul> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/gnustavo/JIRA-REST&gt;</p> <h2>AUTHOR</h2>
<p>Gustavo L. de M. Chaves &lt;gnustavo@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by CPQD &lt;www.cpqd.com.br&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
