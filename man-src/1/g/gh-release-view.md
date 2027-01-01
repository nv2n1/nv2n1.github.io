---
title: "gh-release-view(1)"
name: "gh-release-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-release-view/"
description: "gh-release-view – View information about a release"
---

<p>gh-release-view – View information about a release</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh release view [&lt;tag&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>View information about a GitHub Release.</p>

<p>Without an explicit tag name argument, the latest release in the project is shown.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open the release in the browser   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-release(1)</b></p>
