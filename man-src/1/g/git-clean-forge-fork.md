---
title: "git-clean-forge-fork(1)"
name: "git-clean-forge-fork"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-clean-forge-fork/"
description: "git-clean-forge-fork – create tidy forks for pull requests"
---

<p>git-clean-forge-fork – create tidy forks for pull requests</p> <h2>VERSION</h2>
<p>version 0.007</p> <h2>SYNOPSIS</h2>
<pre><code>git clean-forge-fork [--upstream=REMOTE]</code></pre><h2>DESCRIPTION</h2>
<p>Creates a fork for proposing changes to a project hosted on a git forge, like GitHub or GitLab. Also configures the fork to make it obvious that it only exists for submitting changes, so that the fork clutters up your git forge profile a bit less. Also adds a 'fork' remote to which you can push your proposed changes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--upstream=</b><i>REMOTE</i></dt> 
<dd>Specify the name of the upstream git remote, i.e., what you want to fork. Defaults to &quot;origin&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XDG_CONFIG_HOME/.config/gitforge/access_tokens/<i>DOMAIN</i></dt> 
<dd>Where <i>DOMAIN</i> is the domain name of the git forge (e.g. &quot;github.com&quot;, &quot;salsa.debian.org&quot;), this file should contain an API access token to log in to your account at the git forge. If unset, $XDG_CONFIG_HOME defaults to ~/.config.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>git-nuke-forge-fork</b>(1), <b>git-clean-forge-repo</b>(1)</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017, 2020 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
