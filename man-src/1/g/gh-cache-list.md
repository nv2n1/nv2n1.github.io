---
title: "gh-cache-list(1)"
name: "gh-cache-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-cache-list/"
description: "gh-cache-list – List Github Actions caches"
---

<p>gh-cache-list – List Github Actions caches</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh cache list [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-k</b>, <b>--key</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by cache key prefix  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of caches to fetch  </dd> 
<dt><b>-O</b>, <b>--order</b> <b>&lt;string&gt; (default &quot;desc&quot;)</b></dt> 
<dd>Order of caches returned: {asc|desc}  </dd> 
<dt><b>-r</b>, <b>--ref</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter by ref, formatted as refs/heads/ or refs/pull//merge  </dd> 
<dt><b>-S</b>, <b>--sort</b> <b>&lt;string&gt; (default &quot;last_accessed_at&quot;)</b></dt> 
<dd>Sort fetched caches: {created_at|last_accessed_at|size_in_bytes}  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># List caches for current repository
$ gh cache list
# List caches for specific repository
$ gh cache list --repo cli/cli
# List caches sorted by least recently accessed
$ gh cache list --sort last_accessed_at --order asc
# List caches that have keys matching a prefix (or that match exactly)
$ gh cache list --key key-prefix
# To list caches for a specific branch, replace &lt;branch-name&gt; with the actual branch name
$ gh cache list --ref refs/heads/&lt;branch-name&gt;
# To list caches for a specific pull request, replace &lt;pr-number&gt; with the actual pull request number
$ gh cache list --ref refs/pull/&lt;pr-number&gt;/merge
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-cache(1)</b></p>
