---
title: "gh-label-list(1)"
name: "gh-label-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-label-list/"
description: "gh-label-list – List labels in a repository"
---

<p>gh-label-list – List labels in a repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh label list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Display labels in a GitHub repository.</p>

<p>When using the <b>--search</b> flag results are sorted by best match of the query. This behavior cannot be configured with the <b>--order</b> or <b>--sort</b> flags.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of labels to fetch  </dd> 
<dt><b>--order</b> <b>&lt;string&gt; (default &quot;asc&quot;)</b></dt> 
<dd>Order of labels returned: {asc|desc}  </dd> 
<dt><b>-S</b>, <b>--search</b> <b>&lt;string&gt;</b></dt> 
<dd>Search label names and descriptions  </dd> 
<dt><b>--sort</b> <b>&lt;string&gt; (default &quot;created&quot;)</b></dt> 
<dd>Sort fetched labels: {created|name}  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>List labels in the web browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># sort labels by name
$ gh label list --sort name
# find labels with &quot;bug&quot; in the name or description
$ gh label list --search bug
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-label(1)</b></p>
