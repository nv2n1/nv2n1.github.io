---
title: "gh-repo-fork(1)"
name: "gh-repo-fork"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-fork/"
description: "gh-repo-fork – Create a fork of a repository"
---

<p>gh-repo-fork – Create a fork of a repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo fork [&lt;repository&gt;] [-- &lt;gitflags&gt;...] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Create a fork of a repository.</p>

<p>With no argument, creates a fork of the current repository. Otherwise, forks the specified repository.</p>

<p>By default, the new fork is set to be your <b>origin</b> remote and any existing origin remote is renamed to <b>upstream</b>. To alter this behavior, you can set a name for the new fork's remote with <b>--remote-name</b>.</p>

<p>The <b>upstream</b> remote will be set as the default remote repository.</p>

<p>Additional <b>git clone</b> flags can be passed after <b>--</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--clone</b></dt> 
<dd>Clone the fork  </dd> 
<dt><b>--default-branch-only</b></dt> 
<dd>Only include the default branch in the fork  </dd> 
<dt><b>--fork-name</b> <b>&lt;string&gt;</b></dt> 
<dd>Rename the forked repository  </dd> 
<dt><b>--org</b> <b>&lt;string&gt;</b></dt> 
<dd>Create the fork in an organization  </dd> 
<dt><b>--remote</b></dt> 
<dd>Add a git remote for the fork  </dd> 
<dt><b>--remote-name</b> <b>&lt;string&gt; (default &quot;origin&quot;)</b></dt> 
<dd>Specify the name for the new remote   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-repo(1)</b></p>
