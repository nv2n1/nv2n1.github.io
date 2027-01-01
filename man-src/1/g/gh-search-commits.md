---
title: "gh-search-commits(1)"
name: "gh-search-commits"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-search-commits/"
description: "gh-search-commits – Search for commits"
---

<p>gh-search-commits – Search for commits</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh search commits [&lt;query&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Search for commits on GitHub.</p>

<p>The command supports constructing queries using the GitHub search syntax, using the parameter and qualifier flags, or a combination of the two.</p>

<p>GitHub search syntax is documented at:</p>
<p>⟨https://docs.github.com/search-github/searching-on-github/searching-commits⟩</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--author</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by author  </dd> 
<dt><b>--author-date</b> <b>&lt;date&gt;</b></dt> 
<dd>Filter based on authored date  </dd> 
<dt><b>--author-email</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter on author email  </dd> 
<dt><b>--author-name</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter on author name  </dd> 
<dt><b>--committer</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by committer  </dd> 
<dt><b>--committer-date</b> <b>&lt;date&gt;</b></dt> 
<dd>Filter based on committed date  </dd> 
<dt><b>--committer-email</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter on committer email  </dd> 
<dt><b>--committer-name</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter on committer name  </dd> 
<dt><b>--hash</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by commit hash  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of commits to fetch  </dd> 
<dt><b>--merge</b></dt> 
<dd>Filter on merge commits  </dd> 
<dt><b>--order</b> <b>&lt;string&gt; (default &quot;desc&quot;)</b></dt> 
<dd>Order of commits returned, ignored unless '--sort' flag is specified: {asc|desc}  </dd> 
<dt><b>--owner</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on repository owner  </dd> 
<dt><b>--parent</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by parent hash  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on repository  </dd> 
<dt><b>--sort</b> <b>&lt;string&gt; (default &quot;best-match&quot;)</b></dt> 
<dd>Sort fetched commits: {author-date|committer-date}  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>--tree</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by tree hash  </dd> 
<dt><b>--visibility</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter based on repository visibility: {public|private|internal}  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the search query in the web browser   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># search commits matching set of keywords &quot;readme&quot; and &quot;typo&quot;
$ gh search commits readme typo
# search commits matching phrase &quot;bug fix&quot;
$ gh search commits &quot;bug fix&quot;
# search commits committed by user &quot;monalisa&quot;
$ gh search commits --committer=monalisa
# search commits authored by users with name &quot;Jane Doe&quot;
$ gh search commits --author-name=&quot;Jane Doe&quot;
# search commits matching hash &quot;8dd03144ffdc6c0d486d6b705f9c7fba871ee7c3&quot;
$ gh search commits --hash=8dd03144ffdc6c0d486d6b705f9c7fba871ee7c3
# search commits authored before February 1st, 2022
$ gh search commits --author-date=&quot;&lt;2022-02-01&quot;
 
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-search(1)</b></p>
