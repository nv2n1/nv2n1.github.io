---
title: "gh-ruleset(1)"
name: "gh-ruleset"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-ruleset/"
description: "gh-ruleset – View info about repo rulesets"
---

<p>gh-ruleset – View info about repo rulesets</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh ruleset &lt;command&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Repository rulesets are a way to define a set of rules that apply to a repository. These commands allow you to view information about them.</p>

 <h2>AVAILABLE COMMANDS</h2>
<dl> 
<dt><b>gh-ruleset-check(1)</b></dt> 
<dd>View rules that would apply to a given branch  </dd> 
<dt><b>gh-ruleset-list(1)</b></dt> 
<dd>List rulesets for a repository or organization  </dd> 
<dt><b>gh-ruleset-view(1)</b></dt> 
<dd>View information about a ruleset   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh ruleset list
$ gh ruleset view --repo OWNER/REPO --web
$ gh ruleset check branch-name
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
