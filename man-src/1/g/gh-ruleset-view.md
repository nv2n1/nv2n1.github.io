---
title: "gh-ruleset-view(1)"
name: "gh-ruleset-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-ruleset-view/"
description: "gh-ruleset-view – View information about a ruleset"
---

<p>gh-ruleset-view – View information about a ruleset</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh ruleset view [&lt;ruleset-id&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>View information about a GitHub ruleset.</p>

<p>If no ID is provided, an interactive prompt will be used to choose the ruleset to view.</p>

<p>Use the <b>--parents</b> flag to control whether rulesets configured at higher levels that also apply to the provided repository or organization should be returned. The default is <b>true</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;string&gt;</b></dt> 
<dd>Organization name if the provided ID is an organization-level ruleset  </dd> 
<dt><b>-p</b>, <b>--parents</b> <b>(default true)</b></dt> 
<dd>Whether to include rulesets configured at higher levels that also apply  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the ruleset in the browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Interactively choose a ruleset to view from all rulesets that apply to the current repository
$ gh ruleset view
# Interactively choose a ruleset to view from only rulesets configured in the current repository
$ gh ruleset view --no-parents
# View a ruleset configured in the current repository or any of its parents
$ gh ruleset view 43
# View a ruleset configured in a different repository or any of its parents
$ gh ruleset view 23 --repo owner/repo
# View an organization-level ruleset
$ gh ruleset view 23 --org my-org
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-ruleset(1)</b></p>
