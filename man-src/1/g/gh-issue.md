---
title: "gh-issue(1)"
name: "gh-issue"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-issue/"
description: "gh-issue – Manage issues"
---

<p>gh-issue – Manage issues</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh issue &lt;command&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Work with GitHub issues.</p>

 <h2>GENERAL COMMANDS</h2>
<dl> 
<dt><b>gh-issue-create(1)</b></dt> 
<dd>Create a new issue  </dd> 
<dt><b>gh-issue-list(1)</b></dt> 
<dd>List issues in a repository  </dd> 
<dt><b>gh-issue-status(1)</b></dt> 
<dd>Show status of relevant issues   </dd>
</dl> <h2>TARGETED COMMANDS</h2>
<dl> 
<dt><b>gh-issue-close(1)</b></dt> 
<dd>Close issue  </dd> 
<dt><b>gh-issue-comment(1)</b></dt> 
<dd>Add a comment to an issue  </dd> 
<dt><b>gh-issue-delete(1)</b></dt> 
<dd>Delete issue  </dd> 
<dt><b>gh-issue-develop(1)</b></dt> 
<dd>Manage linked branches for an issue  </dd> 
<dt><b>gh-issue-edit(1)</b></dt> 
<dd>Edit issues  </dd> 
<dt><b>gh-issue-lock(1)</b></dt> 
<dd>Lock issue conversation  </dd> 
<dt><b>gh-issue-pin(1)</b></dt> 
<dd>Pin a issue  </dd> 
<dt><b>gh-issue-reopen(1)</b></dt> 
<dd>Reopen issue  </dd> 
<dt><b>gh-issue-transfer(1)</b></dt> 
<dd>Transfer issue to another repository  </dd> 
<dt><b>gh-issue-unlock(1)</b></dt> 
<dd>Unlock issue conversation  </dd> 
<dt><b>gh-issue-unpin(1)</b></dt> 
<dd>Unpin a issue  </dd> 
<dt><b>gh-issue-view(1)</b></dt> 
<dd>View an issue   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh issue list
$ gh issue create --label bug
$ gh issue view 123 --web
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
