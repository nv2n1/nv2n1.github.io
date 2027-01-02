---
title: "API::GitForge(3)"
name: "api-gitforge"
section: "3"
letter: "a"
url: "/docs/linux/man/3-api-gitforge/"
description: "API::GitForge – generic interface to APIs of sites like GitHub, GitLab etc."
---

<p>API::GitForge – generic interface to APIs of sites like GitHub, GitLab etc.</p> <h2>VERSION</h2>
<p>version 0.007</p> <h2>SYNOPSIS</h2>
<pre><code>    # try to autodetect the forge type; works for GitHub and some others
    my $github = API::GitForge-&gt;new_from_domain(
        domain     =&gt; "github.com",
        access_key =&gt; "12345678"
    );
    # specify the forge type yourself by instantiating the right class
    my $salsa = API::GitForge::GitLab-&gt;new(
        domain     =&gt; "salsa.debian.org",
        access_key =&gt; "abcdef"
    );
    # generic user operations regardless of the forge type
    $github-&gt;clean_fork("spwhitton/git-remote-gcrypt");
    $salsa-&gt;clean_fork("Debian/devscripts");</code></pre><h2>DESCRIPTION</h2>
<p>A <i>git forge</i> is a site like GitHub, GitLab etc. This module provides access to some operations which one might wish to perform against any git forge, wrapping the details of the APIs of particular forges. An example of such an operation is forking a repository into the user's own namespace.</p>
<p>See API::GitForge::Role::GitForge for details of all the currently supported operations. Patches adding other operations, and support for other git forges, are welcome.</p> <h2>FUNCTIONS</h2> <h3>new_from_domain domain =&gt; $domain, access_key =&gt; $key</h3>
<p>Instantiate an object representing the GitForge at $domain which does API::GitForge::Role::GitForge. This function will only succeed for known forges; see %API::GitForge::known_forges. The &quot;access_key&quot; argument is optional; if present, it should be an API key for the forge.</p>

<pre>    $API::GitForge::known_forges{&quot;ourlab.com&quot;} = &quot;API::GitForge::GitLab&quot;;
    my $ourlab = API::GitForge::new_from_domain(
        domain     =&gt; &quot;ourlab.com&quot;,
        access_key =&gt; API::GitForge::forge_access_token(&quot;ourlab.com&quot;)
    );
</pre> <h3>forge_access_token $domain</h3>
<p>Return access token for forge at $domain, assumed to be stored under &quot;$ENV{XDG_CONFIG_HOME}/gitforge/access_tokens/$domain&quot; where the environment variable defaults to &quot;~/.config&quot; if unset.</p> <h3>remote_forge_info $remote</h3>
<p>Look at the URL for git remote $remote, as returned by &quot;git remote get-url&quot;, assume that this remote is a git forge, and return the domain name of that forge and the path to the repository.</p>

<pre>    system qw(git remote add salsa https://salsa.debian.org/spwhitton/foo);
    my ($forge_domain, $forge_repo) = API::GitForge::remote_forge_info(&quot;salsa&quot;);
    say $forge_domain;          # outputs 'salsa.debian.org'
    say $forge_repo;            # outputs 'spwhitton/foo'
</pre> <h2>STATUS</h2>
<p>Unstable. Interface may change.</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2020 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
