---
title: "gh-release-list(1)"
name: "gh-release-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-release-list/"
description: "gh-release-list – List releases in a repository"
---

<p>gh-release-list – List releases in a repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh release list [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--exclude-drafts</b></dt> 
<dd>Exclude draft releases  </dd> 
<dt><b>--exclude-pre-releases</b></dt> 
<dd>Exclude pre-releases  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of items to fetch  </dd> 
<dt><b>-O</b>, <b>--order</b> <b>&lt;string&gt; (default &quot;desc&quot;)</b></dt> 
<dd>Order of releases returned: {asc|desc}  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-release(1)</b></p>
