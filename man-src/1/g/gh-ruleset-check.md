---
title: "gh-ruleset-check(1)"
name: "gh-ruleset-check"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-ruleset-check/"
description: "gh-ruleset-check – View rules that would apply to a given branch"
---

<p>gh-ruleset-check – View rules that would apply to a given branch</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh ruleset check [&lt;branch&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>View information about GitHub rules that apply to a given branch.</p>

<p>The provided branch name does not need to exist; rules will be displayed that would apply to a branch with that name. All rules are returned regardless of where they are configured.</p>

<p>If no branch name is provided, then the current branch will be used.</p>

<p>The <b>--default</b> flag can be used to view rules that apply to the default branch of the repository.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--default</b></dt> 
<dd>Check rules on default branch  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the branch rules page in a web browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># View all rules that apply to the current branch
$ gh ruleset check
# View all rules that apply to a branch named &quot;my-branch&quot; in a different repository
$ gh ruleset check my-branch --repo owner/repo
# View all rules that apply to the default branch in a different repository
$ gh ruleset check --default --repo owner/repo
# View a ruleset configured in a different repository or any of its parents
$ gh ruleset view 23 --repo owner/repo
# View an organization-level ruleset
$ gh ruleset view 23 --org my-org
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-ruleset(1)</b></p>
