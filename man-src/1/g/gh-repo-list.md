---
title: "gh-repo-list(1)"
name: "gh-repo-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-list/"
description: "gh-repo-list – List repositories owned by user or organization"
---

<p>gh-repo-list – List repositories owned by user or organization</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo list [&lt;owner&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List repositories owned by a user or organization.</p>

<p>Note that the list will only include repositories owned by the provided argument, and the <b>--fork</b> or <b>--source</b> flags will not traverse ownership boundaries. For example, when listing the forks in an organization, the output would not include those owned by individual users.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--archived</b></dt> 
<dd>Show only archived repositories  </dd> 
<dt><b>--fork</b></dt> 
<dd>Show only forks  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-l</b>, <b>--language</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by primary coding language  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of repositories to list  </dd> 
<dt><b>--no-archived</b></dt> 
<dd>Omit archived repositories  </dd> 
<dt><b>--source</b></dt> 
<dd>Show only non-forks  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--topic</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter by topic  </dd> 
<dt><b>--visibility</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by repository visibility: {public|private|internal}   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-repo(1)</b></p>
