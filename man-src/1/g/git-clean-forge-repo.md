---
title: "git-clean-forge-repo(1)"
name: "git-clean-forge-repo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-clean-forge-repo/"
description: "git-clean-forge-repo – create repos on git forges with optional features disabled"
---

<p>git-clean-forge-repo – create repos on git forges with optional features disabled</p> <h2>VERSION</h2>
<p>version 0.007</p> <h2>SYNOPSIS</h2>
<pre><code>git clean-forge-repo [--remote=REMOTE]</code></pre><h2>DESCRIPTION</h2>
<p>Creates repos on git forges like GitHub and GitLab, and disables all optional features of those forges. Useful for when you want to use the forge only as an ordinary git host, and nothing more.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--remote=</b><i>REMOTE</i></dt> 
<dd>Specify the name of the git remote you will use to push changes to the repository created by this script. You should already have created this git remote; see &quot;EXAMPLE&quot; below. Defaults to &quot;origin&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    % git init
    % # work on new project
    % git remote add origin https://salsa.debian.org/spwhitton/foo
    % git clean-forge-repo
    % git push -u origin master
</pre> <h2>FILES</h2>
<dl> 
<dt>$XDG_CONFIG_HOME/.config/gitforge/access_tokens/<i>DOMAIN</i></dt> 
<dd>Where <i>DOMAIN</i> is the domain name of the git forge (e.g. &quot;github.com&quot;, &quot;salsa.debian.org&quot;), this file should contain an API access token to log in to your account at the git forge. If unset, $XDG_CONFIG_HOME defaults to ~/.config.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>git-clean-forge-fork</b>(1)</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2020 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
