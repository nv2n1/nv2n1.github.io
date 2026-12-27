---
title: "git-mr(1)"
name: "git-mr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-mr/"
description: "git-mr – Checks out a merge request locally"
---

<p><b>git-mr</b> - Checks out a merge request locally</p> <h2>SYNOPSIS</h2>
<pre><code>git-mr &lt;number&gt; [&lt;remote&gt;]
git-mr &lt;url&gt;
git-mr clean</code></pre><h2>DESCRIPTION</h2>
<p>Fetches merge request head by its number or URl and check it out in a branch named with merge request number.</p> <h2>OPTIONS</h2>
<p>&lt;remote&gt;</p>
<p>The name of the remote to fetch from. Defaults to <b>origin</b>.</p>
<p>&lt;url&gt;</p>
<p>GitLab merge request URL in the format <b>https://gitlab.tld/owner/repository/merge_requests/453</b>.</p> <h2>EXAMPLES</h2>
<p>This checks out merge request <b>!51</b> from remote <b>origin</b> to branch <b>mr/51</b>.</p>
<dl> 
 
<dd> <pre>$ git mr 51
From gitlab.com:owner/repository
 * [new ref]         refs/merge-requests/51/head -&gt; mr/51
Switched to branch 'mr/51'</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Étienne BERSAC <i>bersace03@gmail.com</i> from <a href="/docs/linux/man/1-git-pr/">git-pr</a>(1).</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
