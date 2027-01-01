---
title: "gh-extension-search(1)"
name: "gh-extension-search"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-extension-search/"
description: "gh-extension-search – Search extensions to the GitHub CLI"
---

<p>gh-extension-search – Search extensions to the GitHub CLI</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh extension search [&lt;query&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Search for gh extensions.</p>

<p>With no arguments, this command prints out the first 30 extensions available to install sorted by number of stars. More extensions can be fetched by specifying a higher limit with the <b>--limit</b> flag.</p>

<p>When connected to a terminal, this command prints out three columns. The first has a ✓ if the extension is already installed locally. The second is the full name of the extension repository in <b>OWNER/REPO</b> format. The third is the extension's description.</p>

<p>When not connected to a terminal, the ✓ character is rendered as the word &quot;installed&quot; but otherwise the order and content of the columns are the same.</p>

<p>This command behaves similarly to <b>gh search repos</b> but does not support as many search qualifiers. For a finer grained search of extensions, try using:</p>

<pre>gh search repos --topic &quot;gh-extension&quot;
</pre>

<p>and adding qualifiers as needed. See <b>gh help search repos</b> to learn more about repository search.</p>

<p>For listing just the extensions that are already installed locally, see:</p>

<pre>gh ext list
</pre>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>--license</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter based on license type  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of extensions to fetch  </dd> 
<dt><b>--order</b> <b>&lt;string&gt; (default &quot;desc&quot;)</b></dt> 
<dd>Order of repositories returned, ignored unless '--sort' flag is specified: {asc|desc}  </dd> 
<dt><b>--owner</b> <b>&lt;strings&gt;</b></dt> 
<dd>Filter on owner  </dd> 
<dt><b>--sort</b> <b>&lt;string&gt; (default &quot;best-match&quot;)</b></dt> 
<dd>Sort fetched repositories: {forks|help-wanted-issues|stars|updated}  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the search query in the web browser   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># List the first 30 extensions sorted by star count, descending
$ gh ext search
# List more extensions
$ gh ext search --limit 300
# List extensions matching the term &quot;branch&quot;
$ gh ext search branch
# List extensions owned by organization &quot;github&quot;
$ gh ext search --owner github
# List extensions, sorting by recently updated, ascending
$ gh ext search --sort updated --order asc
# List extensions, filtering by license
$ gh ext search --license MIT
# Open search results in the browser
$ gh ext search -w
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-extension(1)</b></p>
