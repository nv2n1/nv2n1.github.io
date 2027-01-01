---
title: "gh-repo-view(1)"
name: "gh-repo-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-repo-view/"
description: "gh-repo-view – View a repository"
---

<p>gh-repo-view – View a repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh repo view [&lt;repository&gt;] [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Display the description and the README of a GitHub repository.</p>

<p>With no argument, the repository for the current directory is displayed.</p>

<p>With '--web', open the repository in a web browser instead.</p>

<p>With '--branch', view a specific branch of the repository.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--branch</b> <b>&lt;string&gt;</b></dt> 
<dd>View a specific branch of the repository  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>Open a repository in the browser   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-repo(1)</b></p>
