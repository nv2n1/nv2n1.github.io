---
title: "API::GitForge::Role::GitForge(3)"
name: "api-gitforge-role-gitforge"
section: "3"
letter: "a"
url: "/docs/linux/man/3-api-gitforge-role-gitforge/"
description: "API::GitForge::Role::GitForge – role implementing generic git forge operations"
---

<p>API::GitForge::Role::GitForge – role implementing generic git forge operations</p> <h2>VERSION</h2>
<p>version 0.007</p> <h2>DESCRIPTION</h2>
<p>Operations which one might wish to perform against any git forge. See API::GitForge.</p>
<p>In this documentation, &quot;example.com&quot; should be replaced with the domain at which your git forge is hosted, e.g. &quot;salsa.debian.org&quot;.</p> <h2>METHODS</h2> <h3>new(domain =&gt; $domain, access_token =&gt; $token)</h3>
<p>Instantiate an object representing the GitForge at $domain. The &quot;access_key&quot; argument is optional; if present, it should be an API key for the forge.</p> <h3>ensure_repo($repo)</h3>
<p>Create a new repo at &quot;https://example.com/$repo&quot;.</p> <h3>clean_repo($repo)</h3>
<p>Create a new repo at &quot;https://example.com/$repo&quot; and turn off optional forge features.</p> <h3>ensure_fork($upstream)</h3>
<p>Ensure that the current user has a fork of the repo at &quot;https://example.com/$upstream&quot;, and return URI to that fork suitable for adding as a git remote.</p> <h3>clean_fork($upstream)</h3>
<p>Ensure that the current user has a fork of the repo at &quot;https://example.com/$upstream&quot;, config that fork to make it obvious it's only there for submitting change proposals, and return URI to fork suitable for adding as a git remote.</p> <h3>nuke_fork($upstream)</h3>
<p>Delete the user's fork of the repo at &quot;https://example.com/$upstream&quot;.</p> <h3>clean_config_repo($repo)</h3>
<p>Turn off optional forge features for repo at &quot;https://example.com/$repo&quot;.</p> <h3>clean_config_fork($upstream)</h3>
<p>Configure user's fork of repo at &quot;https://example.com/$upstream&quot; to make it obvious that it's only there for submitting change proposals.</p> <h2>STATUS</h2>
<p>Unstable. Interface may change.</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2020 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
