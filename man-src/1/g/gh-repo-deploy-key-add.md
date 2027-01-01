---
title: "gh-repo-deploy-key-add(1)"
name: "gh-repo-deploy-key-add"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-deploy-key-add/"
description: "gh-repo-deploy-key-add – Add a deploy key to a GitHub repository"
---

<p>gh-repo-deploy-key-add – Add a deploy key to a GitHub repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo deploy-key add &lt;key-file&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Add a deploy key to a GitHub repository.</p>

<p>Note that any key added by gh will be associated with the current authentication token. If you de-authorize the GitHub CLI app or authentication token from your account, any deploy keys added by GitHub CLI will be removed as well.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-w</b>, <b>--allow-write</b></dt> 
<dd>Allow write access for the key  </dd> 
<dt><b>-t</b>, <b>--title</b> <b>&lt;string&gt;</b></dt> 
<dd>Title of the new key   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># generate a passwordless SSH key and add it as a deploy key to a repository
$ ssh-keygen -t ed25519 -C &quot;my description&quot; -N &quot;&quot; -f ~/.ssh/gh-test
$ gh repo deploy-key add ~/.ssh/gh-test.pub
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-repo-deploy-key(1)</b></p>
