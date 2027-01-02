---
title: "Net::GitHub::V3::OAuth(3)"
name: "net-github-v3-oauth"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github-v3-oauth/"
description: "Net::GitHub::V3::OAuth – GitHub OAuth API"
---

<p>Net::GitHub::V3::OAuth – GitHub OAuth API</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub::V3;
    my $gh = Net::GitHub::V3-&gt;new; # read L&lt;Net::GitHub::V3&gt; to set right authentication info
    my $oauth = $gh-&gt;oauth;</code></pre><h3>DESCRIPTION</h3><p>For Web Application Flow, we suggest to use Net::OAuth.</p><p>For Non-Web Application Flow, read the Net::GitHub FAQ.</p><h3>METHODS</h3><p>OAuth</p><p>&lt;http://developer.github.com/v3/oauth/&gt;</p><dl> 
<dt>authorizations</dt> 
<dd> <pre>    my @authorizations = $oauth-&gt;authorizations();
    </pre> </dd> 
<dt>authorization</dt> 
<dd> <pre>    my $authorization  = $oauth-&gt;authorization($authorization_id);
    </pre> </dd> 
<dt>create_authorization</dt> 
 
<dt>update_authorization</dt> 
<dd> <pre>    my $oauth = $oauth-&gt;create_authorization( {
        scopes =&gt; ['public_repo'],
        note   =&gt; 'admin script',
    } );
    my $oauth = $oauth-&gt;update_authorization( $authorization_id, $new_authorization_data );
    </pre> </dd> 
<dt>delete</dt> 
<dd> <pre>    my $is_deleted = $oauth-&gt;delete_authorization($authorization_id);
    </pre> </dd>
</dl><h2>AUTHOR &amp; COPYRIGHT &amp; LICENSE</h2>
<p>Refer Net::GitHub</p>
