---
title: "GitLab::API::v4::WWWClient(3)"
name: "gitlab-api-v4-wwwclient"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gitlab-api-v4-wwwclient/"
description: "GitLab::API::v4::WWWClient – A client that works against the GitLab web site."
---

<p>GitLab::API::v4::WWWClient – A client that works against the GitLab web site.</p> <h2>SYNOPSIS</h2>
<pre><code>    use GitLab::API::v4::WWWClient;
    
    my $client = GitLab::API::v4::WWWClient-&gt;new(
        url =&gt; 'https://git.example.com/',
    );
    
    $client-&gt;sign_in( $username, $password );
    
    my $res = $client-&gt;get( $path );</code></pre><h2>DESCRIPTION</h2>
<p>This class makes it possible to interact with the GitLab web site.</p> <h2>REQUIRED ARGUMENTS</h2> <h3>url</h3>
<p>This is the base URL to your GitLab web site.</p> <h2>METHODS</h2> <h3>sign_in</h3>
<pre>    $client-&gt;sign_in( $username, $password );
</pre>
<p>Signs in the client given the username and password.</p> <h3>get</h3>
<pre>    my $res = $client-&gt;get( $path );
</pre>
<p>Gets the path and returns the HTTP::Tiny response hash.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GitLab::API::v4.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GitLab::API::v4.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GitLab::API::v4.</p>
