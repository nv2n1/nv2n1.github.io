---
title: "gitlab-api-v4(1)"
name: "gitlab-api-v4"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitlab-api-v4/"
description: "gitlab-api-v4 – Command line interface to the GitLab API v4."
---

<p>gitlab-api-v4 – Command line interface to the GitLab API v4.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Generally:
    gitlab-api-v4 [&lt;options&gt;] &lt;method&gt; [&lt;arg&gt; ...] [&lt;param&gt;:&lt;value&gt; ...]
    
    # List all groups:
    gitlab-api-v4 groups
    
    # List information about a project:
    gitlab-api-v4 project &lt;project_id&gt;
    
    # Create an admin user:
    gitlab-api-v4 create-user \
        username:foo \
        password:xxxxxxxx \
        email:user@example.com \
        "name:Foo Smith" \
        admin:1</code></pre><h2>CONFIGURING</h2>
<p>You may configure this module with environment variables, command line options, and a configuration file. To setup the configuration file run:</p>

<pre>    gitlab-api-v4 configure
</pre>
<p>This will ask several interactive questions to help you configure this script. The information, which may include GitLab authentication tokens, is stored in &quot;~/.gitlab-api-v4.json&quot;.</p>
<p>Read more at GitLab::API::v4::Config.</p> <h2>OPTIONS</h2> <h3>url</h3>
<pre>    --url=&lt;url&gt;
</pre>
<p>Sets &quot;url&quot; in GitLab::API::v4.</p> <h3>access-token</h3>
<pre>    --access-token=&lt;token&gt;
</pre>
<p>Sets &quot;access_token&quot; in GitLab::API::v4.</p> <h3>private-token</h3>
<pre>    --private-token=&lt;token&gt;
</pre>
<p>Sets &quot;private_token&quot; in GitLab::API::v4.</p> <h3>retries</h3>
<pre>    --retries=&lt;count&gt;
</pre>
<p>Sets &quot;retries&quot; in GitLab::API::v4.</p> <h3>all</h3>
<pre>    --all
    -a
</pre>
<p>Retrieves all results when the results would normally be paged. See &quot;all&quot; in GitLab::API::v4::Paginator for details.</p> <h3>pretty</h3>
<pre>    --pretty
    -p
</pre>
<p>Enables the &quot;pretty&quot; in JSON::PP feature.</p> <h3>canonical</h3>
<pre>    --canonical
    -c
</pre>
<p>Enables the &quot;canonical&quot; in JSON::PP feature.</p> <h2>API METHOD</h2>
<pre>    &lt;method&gt;
</pre>
<p>The API method to call - one of the methods documented in &quot;API METHODS&quot; in GitLab::API::v4.</p> <h2>API ARGUMENTS</h2>
<pre>    &lt;arg&gt; ...
</pre>
<p>Any arguments that the &quot;API METHOD&quot; requires.</p> <h2>API PARAMETERS</h2>
<pre>    &lt;param&gt;:&lt;value&gt; ...
</pre>
<p>Any parameters that the &quot;API METHOD&quot; accepts.</p> <h3>access-level</h3>
<pre>    access-level:guest
    access-level:reporter
    access-level:developer
    access-level:master
    access-level:owner
</pre>
<p>There are mappings setup for the various &quot;access-level&quot; parameters so that you can, for example, specify &quot;access-level:guest&quot; and it will be automatically converted to &quot;access-level:10&quot;.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GitLab::API::v4.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GitLab::API::v4.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See &quot;COPYRIGHT AND LICENSE&quot; in GitLab::API::v4.</p>
