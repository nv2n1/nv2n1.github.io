---
title: "gh-pr-list(1)"
name: "gh-pr-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-pr-list/"
description: "gh-pr-list – List pull requests in a repository"
---

<p>gh-pr-list – List pull requests in a repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh pr list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List pull requests in a GitHub repository.</p>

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
<dt><b>-B</b>, <b>--base</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by base branch  </dd> 
<dt><b>-d</b>, <b>--draft</b></dt> 
<dd>Filter by draft state  </dd> 
<dt><b>-H</b>, <b>--head</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by head branch  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-l</b>, <b>--label</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter by label  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of items to fetch  </dd> 
<dt><b>-S</b>, <b>--search</b> <b>&lt;query&gt;</b></dt> 
<dd>Search pull requests with query  </dd> 
<dt><b>-s</b>, <b>--state</b> <b>&lt;string&gt; (default &quot;open&quot;)</b></dt> 
<dd>Filter by state: {open|closed|merged|all}  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>List pull requests in the web browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>List PRs authored by you
$ gh pr list --author &quot;@me&quot;
List only PRs with all of the given labels
$ gh pr list --label bug --label &quot;priority 1&quot;
Filter PRs using search syntax
$ gh pr list --search &quot;status:success review:required&quot;
Find a PR that introduced a given commit
$ gh pr list --search &quot;&lt;SHA&gt;&quot; --state merged
 	
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-pr(1)</b></p>
