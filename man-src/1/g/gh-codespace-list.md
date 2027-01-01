---
title: "gh-codespace-list(1)"
name: "gh-codespace-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-list/"
description: "gh-codespace-list – List codespaces"
---

<p>gh-codespace-list – List codespaces</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace list [flags]</code></pre><h2>DESCRIPTION</h2>
<p>List codespaces of the authenticated user.</p>

<p>Alternatively, organization administrators may list all codespaces billed to the organization.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-L</b>, <b>--limit</b> <b>&lt;int&gt; (default 30)</b></dt> 
<dd>Maximum number of codespaces to list  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;login&gt;</b></dt> 
<dd>The login handle of the organization to list codespaces for (admin-only)  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>Repository name with owner: user/repo  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;  </dd> 
<dt><b>-u</b>, <b>--user</b> <b>&lt;username&gt;</b></dt> 
<dd>The username to list codespaces for (used with --org)  </dd> 
<dt><b>-w</b>, <b>--web</b></dt> 
<dd>List codespaces in the web browser, cannot be used with --user or --org   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-codespace(1)</b></p>
