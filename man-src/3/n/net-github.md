---
title: "Net::GitHub(3)"
name: "net-github"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-github/"
description: "Net::GitHub – Perl Interface for github.com"
---

<p>Net::GitHub – Perl Interface for github.com</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::GitHub;
    my $github = Net::GitHub-&gt;new(  # Net::GitHub::V3
        login =&gt; 'fayland', pass =&gt; 'secret'
    );
    # If you use two factor authentication you can pass in the OTP. Do
    # note that OTPs expire quickly and you will need to generate an oauth
    # token to do anything non-trivial.
    my $github = Net::GitHub-&gt;new(
        login =&gt;   'fayland',
        pass =&gt;    'secret',
        otp =&gt;     '123456',
    );
    # Pass api_url for GitHub Enterprise installations. Do not include a
    # trailing slash
    my $github = Net::GitHub-&gt;new(  # Net::GitHub::V3
        login =&gt;   'fayland',
        pass =&gt;    'secret',
        api_url =&gt; 'https://gits.aresweet.com/api/v3'
    );
    # suggested
    # use OAuth to create token with user/pass
    my $github = Net::GitHub-&gt;new(  # Net::GitHub::V3
        access_token =&gt; $token
    );
    # L&lt;Net::GitHub::V3::Users&gt;
    my $user = $github-&gt;user-&gt;show('nothingmuch');
    $github-&gt;user-&gt;update( bio =&gt; 'Just Another Perl Programmer' );
    # L&lt;Net::GitHub::V3::Repos&gt;
    my @repos = $github-&gt;repos-&gt;list;
    my $rp = $github-&gt;repos-&gt;create( {
        "name" =&gt; "Hello-World",
        "description" =&gt; "This is your first repo",
        "homepage" =&gt; "https://github.com"
    } );</code></pre><h2>DESCRIPTION</h2>
<p>&lt;http://github.com&gt; is a popular git host.</p>
<p>This distribution provides easy methods to access GitHub via their APIs.</p>
<p>Check &lt;http://developer.github.com/&gt; for more details of the GitHub APIs.</p>
<p>Read Net::GitHub::V3 for API usage.</p>
<p>Read Net::GitHub::V4 for GitHub GraphQL API.</p>
<p>If you prefer object oriented way, Pithub is 'There is more than one way to do it'.</p> <h3>FAQ</h3>
<dl> 
<dt>•</dt> 
<dd>create access_token for Non-Web Application  <pre>    my $gh = Net::GitHub::V3-&gt;new( login =&gt; 'fayland', pass =&gt; 'secret' );
    my $oauth = $gh-&gt;oauth;
    my $o = $oauth-&gt;create_authorization( {
        scopes =&gt; ['user', 'public_repo', 'repo', 'gist'], # just ['public_repo']
        note   =&gt; 'test purpose',
    } );
    print $o-&gt;{token};
    </pre> <p>after create the token, you can use it without your password publicly written</p>  <pre>    my $github = Net::GitHub-&gt;new(
        access_token =&gt; $token, # from above
    );
    </pre> </dd>
</dl> <h2>Git</h2>
<p>&lt;http://github.com/fayland/perl-net-github/&gt;</p> <h2>SEE ALSO</h2>
<p>Pithub</p> <h2>AUTHOR</h2>
<p>Fayland Lam, &quot;&lt;fayland at gmail.com&gt;&quot;</p>
<p>Everyone who is listed in <b>Changes</b>.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 Fayland Lam all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
