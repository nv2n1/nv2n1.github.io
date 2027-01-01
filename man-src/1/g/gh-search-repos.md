---
title: "gh-search-repos(1)"
name: "gh-search-repos"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-search-repos/"
description: "gh-search-repos – Search for repositories"
---

<p>gh-search-repos – Search for repositories</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh search repos [&lt;query&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Search for repositories on GitHub.</p>

<p>The command supports constructing queries using the GitHub search syntax, using the parameter and qualifier flags, or a combination of the two.</p>

<p>GitHub search syntax is documented at:</p>
<p>⟨https://docs.github.com/search-github/searching-on-github/searching-for-repositories⟩</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--archived</b></dt> 
<dd>Filter based on the repository archived state {true|false}  </dd> 
<dt><b>--created</b> <b>&lt;date&gt;</b></dt> 
<dd>Filter based on created at date  </dd> 
<dt><b>--followers</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter based on number of followers  </dd> 
<dt><b>--forks</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter on number of forks  </dd> 
<dt><b>--good-first-issues</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter on number of issues with the 'good first issue' label  </dd> 
<dt><b>--help-wanted-issues</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter on number of issues with the 'help wanted' label  </dd> 
<dt><b>--include-forks</b> <b>&lt;string&gt;</b></dt> 
<dd>Include forks in fetched repositories: {false|true|only}  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>--language</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter based on the coding language  </dd> 
<dt><b>--license</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter based on license type  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of repositories to fetch  </dd> 
<dt><b>--match</b> <b>&lt;strings&gt;</b></dt> 
<dd>Restrict search to specific field of repository: {name|description|readme}  </dd> 
<dt><b>--number-topics</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter on number of topics  </dd> 
<dt><b>--order</b> <b>&lt;string&gt; (default &quot;desc&quot;)</b></dt> 
<dd>Order of repositories returned, ignored unless '--sort' flag is specified: {asc|desc}  </dd> 
<dt><b>--owner</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on owner  </dd> 
<dt><b>--size</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter on a size range, in kilobytes  </dd> 
<dt><b>--sort</b> <b>&lt;string&gt; (default &quot;best-match&quot;)</b></dt> 
<dd>Sort fetched repositories: {forks|help-wanted-issues|stars|updated}  </dd> 
<dt><b>--stars</b> <b>&lt;number&gt;</b></dt> 
<dd>Filter on number of stars  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--topic</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on topic  </dd> 
<dt><b>--updated</b> <b>&lt;date&gt;</b></dt> 
<dd>Filter on last updated at date  </dd> 
<dt><b>--visibility</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter based on visibility: {public|private|internal}  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the search query in the web browser   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># search repositories matching set of keywords &quot;cli&quot; and &quot;shell&quot;
$ gh search repos cli shell
# search repositories matching phrase &quot;vim plugin&quot;
$ gh search repos &quot;vim plugin&quot;
# search repositories public repos in the microsoft organization
$ gh search repos --owner=microsoft --visibility=public
# search repositories with a set of topics
$ gh search repos --topic=unix,terminal
# search repositories by coding language and number of good first issues
$ gh search repos --language=go --good-first-issues=&quot;&gt;=10&quot;
# search repositories without topic &quot;linux&quot;
$ gh search repos -- -topic:linux
# search repositories excluding archived repositories
$ gh search repos --archived=false
 
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-search(1)</b></p>
