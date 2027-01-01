---
title: "gh-issue-develop(1)"
name: "gh-issue-develop"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-issue-develop/"
description: "gh-issue-develop – Manage linked branches for an issue"
---

<p>gh-issue-develop – Manage linked branches for an issue</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh issue develop {&lt;number&gt; | &lt;url&gt;} [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--base</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the base branch you want to make your new branch from  </dd> 
<dt><b>--branch-repo</b> <b>&lt;string&gt;</b></dt> 
<dd>Name or URL of the repository where you want to create your new branch  </dd> 
<dt><b>-c</b>, <b>--checkout</b></dt> 
<dd>Checkout the branch after creating it  </dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List linked branches for the issue  </dd> 
<dt><b>-n</b>, <b>--name</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the branch to create   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># List branches for issue 123
$ gh issue develop --list 123
# List branches for issue 123 in repo cli/cli
$ gh issue develop --list --repo cli/cli 123
# Create a branch for issue 123 based on the my-feature branch
$ gh issue develop 123 --base my-feature
# Create a branch for issue 123 and checkout it out
$ gh issue develop 123 --checkout
# Create a branch in repo monalisa/cli for issue 123 in repo cli/cli
$ gh issue develop 123 --repo cli/cli --branch-repo monalisa/cli
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-issue(1)</b></p>
