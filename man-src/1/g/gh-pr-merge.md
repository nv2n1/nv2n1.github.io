---
title: "gh-pr-merge(1)"
name: "gh-pr-merge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-merge/"
description: "gh-pr-merge – Merge a pull request"
---

<p>gh-pr-merge – Merge a pull request</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr merge [&lt;number&gt; | &lt;url&gt; | &lt;branch&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Merge a pull request on GitHub.</p>

<p>Without an argument, the pull request that belongs to the current branch is selected.</p>

<p>When targeting a branch that requires a merge queue, no merge strategy is required. If required checks have not yet passed, auto-merge will be enabled. If required checks have passed, the pull request will be added to the merge queue. To bypass a merge queue and merge directly, pass the <b>--admin</b> flag.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--admin</b></dt> 
<dd>Use administrator privileges to merge a pull request that does not meet requirements  </dd> 
<dt><b>-A</b>, <b>--author-email</b> <b>&lt;text&gt;</b></dt> 
<dd>Email text for merge commit author  </dd> 
<dt><b>--auto</b></dt> 
<dd>Automatically merge only after necessary requirements are met  </dd> 
<dt><b>-b</b>, <b>--body</b> <b>&lt;text&gt;</b></dt> 
<dd>Body text for the merge commit  </dd> 
<dt><b>-F</b>, <b>--body-file</b> <b>&lt;file&gt;</b></dt> 
<dd>Read body text from file (use &quot;-&quot; to read from standard input)  </dd> 
<dt><b>-d</b>, <b>--delete-branch</b></dt> 
<dd>Delete the local and remote branch after merge  </dd> 
<dt><b>--disable-auto</b></dt> 
<dd>Disable auto-merge for this pull request  </dd> 
<dt><b>--match-head-commit</b> <b>&lt;SHA&gt;</b></dt> 
<dd>Commit SHA that the pull request head must match to allow merge  </dd> 
<dt><b>-m</b>, <b>--merge</b></dt> 
<dd>Merge the commits with the base branch  </dd> 
<dt><b>-r</b>, <b>--rebase</b></dt> 
<dd>Rebase the commits onto the base branch  </dd> 
<dt><b>-s</b>, <b>--squash</b></dt> 
<dd>Squash the commits into one commit and merge it into the base branch  </dd> 
<dt><b>-t</b>, <b>--subject</b> <b>&lt;text&gt;</b></dt> 
<dd>Subject text for the merge commit   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
