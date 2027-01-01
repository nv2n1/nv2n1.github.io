---
title: "gh-search-code(1)"
name: "gh-search-code"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-search-code/"
description: "gh-search-code – Search within code"
---

<p>gh-search-code – Search within code</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh search code &lt;query&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Search within code in GitHub repositories.</p>

<p>The search syntax is documented at:</p>
<p>⟨https://docs.github.com/search-github/searching-on-github/searching-code⟩</p>

<p>Note that these search results are powered by what is now a legacy GitHub code search engine. The results might not match what is seen on github.com, and new features like regex search are not yet available via the GitHub API.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--extension</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter on file extension  </dd> 
<dt><b>--filename</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter on filename  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>--language</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter results by language  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of code results to fetch  </dd> 
<dt><b>--match</b> <b>&lt;strings&gt;</b></dt> 
<dd>Restrict search to file contents or file path: {file|path}  </dd> 
<dt><b>--owner</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on owner  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on repository  </dd> 
<dt><b>--size</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter on size range, in kilobytes  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the search query in the web browser   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># search code matching &quot;react&quot; and &quot;lifecycle&quot;
$ gh search code react lifecycle
# search code matching &quot;error handling&quot; 
$ gh search code &quot;error handling&quot;
	
# search code matching &quot;deque&quot; in Python files
$ gh search code deque --language=python
# search code matching &quot;cli&quot; in repositories owned by microsoft organization
$ gh search code cli --owner=microsoft
# search code matching &quot;panic&quot; in the GitHub CLI repository
$ gh search code panic --repo cli/cli
# search code matching keyword &quot;lint&quot; in package.json files
$ gh search code lint --filename package.json
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-search(1)</b></p>
