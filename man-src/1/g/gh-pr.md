---
title: "gh-pr(1)"
name: "gh-pr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr/"
description: "gh-pr – Manage pull requests"
---

<p>gh-pr – Manage pull requests</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr &lt;command&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Work with GitHub pull requests.</p>

 <h2>GENERAL COMMANDS</h2>
<dl> 
<dt><b>gh-pr-create(1)</b></dt> 
<dd>Create a pull request  </dd> 
<dt><b>gh-pr-list(1)</b></dt> 
<dd>List pull requests in a repository  </dd> 
<dt><b>gh-pr-status(1)</b></dt> 
<dd>Show status of relevant pull requests   </dd>
</dl> <h2>TARGETED COMMANDS</h2>
<dl> 
<dt><b>gh-pr-checkout(1)</b></dt> 
<dd>Check out a pull request in git  </dd> 
<dt><b>gh-pr-checks(1)</b></dt> 
<dd>Show CI status for a single pull request  </dd> 
<dt><b>gh-pr-close(1)</b></dt> 
<dd>Close a pull request  </dd> 
<dt><b>gh-pr-comment(1)</b></dt> 
<dd>Add a comment to a pull request  </dd> 
<dt><b>gh-pr-diff(1)</b></dt> 
<dd>View changes in a pull request  </dd> 
<dt><b>gh-pr-edit(1)</b></dt> 
<dd>Edit a pull request  </dd> 
<dt><b>gh-pr-lock(1)</b></dt> 
<dd>Lock pull request conversation  </dd> 
<dt><b>gh-pr-merge(1)</b></dt> 
<dd>Merge a pull request  </dd> 
<dt><b>gh-pr-ready(1)</b></dt> 
<dd>Mark a pull request as ready for review  </dd> 
<dt><b>gh-pr-reopen(1)</b></dt> 
<dd>Reopen a pull request  </dd> 
<dt><b>gh-pr-review(1)</b></dt> 
<dd>Add a review to a pull request  </dd> 
<dt><b>gh-pr-unlock(1)</b></dt> 
<dd>Unlock pull request conversation  </dd> 
<dt><b>gh-pr-view(1)</b></dt> 
<dd>View a pull request   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh pr checkout 353
$ gh pr create --fill
$ gh pr view --web
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
