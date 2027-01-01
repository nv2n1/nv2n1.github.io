---
title: "gh-issue-list(1)"
name: "gh-issue-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-issue-list/"
description: "gh-issue-list – List issues in a repository"
---

<p>gh-issue-list – List issues in a repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh issue list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List issues in a GitHub repository.</p>

<p>The search query syntax is documented here:</p>
<p>⟨https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests⟩</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--app</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by GitHub App author  </dd> 
<dt><b>-a</b>, <b>--assignee</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by assignee  </dd> 
<dt><b>-A</b>, <b>--author</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by author  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-l</b>, <b>--label</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter by label  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of issues to fetch  </dd> 
<dt><b>--mention</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by mention  </dd> 
<dt><b>-m</b>, <b>--milestone</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by milestone number or title  </dd> 
<dt><b>-S</b>, <b>--search</b> <b>&lt;query&gt;</b></dt> 
<dd>Search issues with query  </dd> 
<dt><b>-s</b>, <b>--state</b> <b>&lt;string&gt; (default &quot;open&quot;)</b></dt> 
<dd>Filter by state: {open|closed|all}  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>List issues in the web browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh issue list --label &quot;bug&quot; --label &quot;help wanted&quot;
$ gh issue list --author monalisa
$ gh issue list --assignee &quot;@me&quot;
$ gh issue list --milestone &quot;The big 1.0&quot;
$ gh issue list --search &quot;error no:assignee sort:created-asc&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-issue(1)</b></p>
