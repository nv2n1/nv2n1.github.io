---
title: "git-nuke-forge-fork(1)"
name: "git-nuke-forge-fork"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-nuke-forge-fork/"
description: "git-nuke-forge-fork – delete forks created by git-clean-forge-fork(1)"
---

<p>git-nuke-forge-fork – delete forks created by git-clean-forge-fork(1)</p> <h2>VERSION</h2>
<p>version 0.007</p> <h2>SYNOPSIS</h2>
<pre><code>git nuke-forge-fork [--upstream=REMOTE]</code></pre><h2>DESCRIPTION</h2>
<p>Deletes forks created by <b>git-clean-forge-fork</b>(1). Useful to clean up your git forge profile after your proposed changes have been included upstream.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--upstream=</b><i>REMOTE</i></dt> 
<dd>Specify the name of the upstream git remote, i.e., what you previously forked. Defaults to &quot;origin&quot;.</dd>
</dl> <h2>FILES</h2>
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
