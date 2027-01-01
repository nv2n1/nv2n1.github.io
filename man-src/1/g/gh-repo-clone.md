---
title: "gh-repo-clone(1)"
name: "gh-repo-clone"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-clone/"
description: "gh-repo-clone – Clone a repository locally"
---

<p>gh-repo-clone – Clone a repository locally</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo clone &lt;repository&gt; [&lt;directory&gt;] [-- &lt;gitflags&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Clone a GitHub repository locally. Pass additional <b>git clone</b> flags by listing them after <b>--</b>.</p>

<p>If the <b>OWNER/</b> portion of the <b>OWNER/REPO</b> repository argument is omitted, it defaults to the name of the authenticating user.</p>

<p>If the repository is a fork, its parent repository will be added as an additional git remote called <b>upstream</b>. The remote name can be configured using <b>--upstream-remote-name</b>. The <b>--upstream-remote-name</b> option supports an <b>@owner</b> value which will name the remote after the owner of the parent repository.</p>

<p>If the repository is a fork, its parent repository will be set as the default remote repository.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b>, <b>--upstream-remote-name</b> <b>&lt;string&gt; (default &quot;upstream&quot;)</b></dt> 
<dd>Upstream remote name when cloning a fork   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-repo(1)</b></p>
