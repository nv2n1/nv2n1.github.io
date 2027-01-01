---
title: "gh-ruleset-list(1)"
name: "gh-ruleset-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-ruleset-list/"
description: "gh-ruleset-list – List rulesets for a repository or organization"
---

<p>gh-ruleset-list – List rulesets for a repository or organization</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh ruleset list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List GitHub rulesets for a repository or organization.</p>

<p>If no options are provided, the current repository's rulesets are listed. You can query a different repository's rulesets by using the <b>--repo</b> flag. You can also use the <b>--org</b> flag to list rulesets configured for the provided organization.</p>

<p>Use the <b>--parents</b> flag to control whether rulesets configured at higher levels that also apply to the provided repository or organization should be returned. The default is <b>true</b>.</p>

<p>Your access token must have the <b>admin:org</b> scope to use the <b>--org</b> flag, which can be granted by running <b>gh auth refresh -s admin:org</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of rulesets to list  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;string&gt;</b></dt> 
<dd>List organization-wide rulesets for the provided organization  </dd> 
<dt><b>-p</b>, <b>--parents</b> <b>(default true)</b></dt> 
<dd>Whether to include rulesets configured at higher levels that also apply  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the list of rulesets in the web browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># List rulesets in the current repository
$ gh ruleset list
# List rulesets in a different repository, including those configured at higher levels
$ gh ruleset list --repo owner/repo --parents
# List rulesets in an organization
$ gh ruleset list --org org-name
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-ruleset(1)</b></p>
