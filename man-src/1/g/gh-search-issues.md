---
title: "gh-search-issues(1)"
name: "gh-search-issues"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-search-issues/"
description: "gh-search-issues – Search for issues"
---

<p>gh-search-issues – Search for issues</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh search issues [&lt;query&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Search for issues on GitHub.</p>

<p>The command supports constructing queries using the GitHub search syntax, using the parameter and qualifier flags, or a combination of the two.</p>

<p>GitHub search syntax is documented at:</p>
<p>⟨https://docs.github.com/search-github/searching-on-github/searching-issues-and-pull-requests⟩</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--app</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by GitHub App author  </dd> 
<dt><b>--archived</b></dt> 
<dd>Filter based on the repository archived state {true|false}  </dd> 
<dt><b>--assignee</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by assignee  </dd> 
<dt><b>--author</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by author  </dd> 
<dt><b>--closed</b> <b>&lt;date&gt;</b></dt> 
<dd>Filter on closed at date  </dd> 
<dt><b>--commenter</b> <b>&lt;user&gt;</b></dt> 
<dd>Filter based on comments by user  </dd> 
<dt><b>--comments</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter on number of comments  </dd> 
<dt><b>--created</b> <b>&lt;date&gt;</b></dt> 
<dd>Filter based on created at date  </dd> 
<dt><b>--include-prs</b></dt> 
<dd>Include pull requests in results  </dd> 
<dt><b>--interactions</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter on number of reactions and comments  </dd> 
<dt><b>--involves</b> <b>&lt;user&gt;</b></dt> 
<dd>Filter based on involvement of user  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>--label</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on label  </dd> 
<dt><b>--language</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter based on the coding language  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of results to fetch  </dd> 
<dt><b>--locked</b></dt> 
<dd>Filter on locked conversation status  </dd> 
<dt><b>--match</b> <b>&lt;strings&gt;</b></dt> 
<dd>Restrict search to specific field of issue: {title|body|comments}  </dd> 
<dt><b>--mentions</b> <b>&lt;user&gt;</b></dt> 
<dd>Filter based on user mentions  </dd> 
<dt><b>--milestone</b> <b>&lt;title&gt;</b></dt> 
<dd>Filter by milestone title  </dd> 
<dt><b>--no-assignee</b></dt> 
<dd>Filter on missing assignee  </dd> 
<dt><b>--no-label</b></dt> 
<dd>Filter on missing label  </dd> 
<dt><b>--no-milestone</b></dt> 
<dd>Filter on missing milestone  </dd> 
<dt><b>--no-project</b></dt> 
<dd>Filter on missing project  </dd> 
<dt><b>--order</b> <b>&lt;string&gt; (default &quot;desc&quot;)</b></dt> 
<dd>Order of results returned, ignored unless '--sort' flag is specified: {asc|desc}  </dd> 
<dt><b>--owner</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on repository owner  </dd> 
<dt><b>--project</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter on project board number  </dd> 
<dt><b>--reactions</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter on number of reactions  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on repository  </dd> 
<dt><b>--sort</b> <b>&lt;string&gt; (default &quot;best-match&quot;)</b></dt> 
<dd>Sort fetched results: {comments|created|interactions|reactions|reactions-+1|reactions--1|reactions-heart|reactions-smile|reactions-tada|reactions-thinking_face|updated}  </dd> 
<dt><b>--state</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter based on state: {open|closed}  </dd> 
<dt><b>--team-mentions</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter based on team mentions  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--updated</b> <b>&lt;date&gt;</b></dt> 
<dd>Filter on last updated at date  </dd> 
<dt><b>--visibility</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter based on repository visibility: {public|private|internal}  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the search query in the web browser   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># search issues matching set of keywords &quot;readme&quot; and &quot;typo&quot;
$ gh search issues readme typo
# search issues matching phrase &quot;broken feature&quot;
$ gh search issues &quot;broken feature&quot;
# search issues and pull requests in cli organization
$ gh search issues --include-prs --owner=cli
# search open issues assigned to yourself
$ gh search issues --assignee=@me --state=open
# search issues with numerous comments
$ gh search issues --comments=&quot;&gt;100&quot;
# search issues without label &quot;bug&quot;
$ gh search issues -- -label:bug
# search issues only from un-archived repositories (default is all repositories)
$ gh search issues --owner github --archived=false
 
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-search(1)</b></p>
