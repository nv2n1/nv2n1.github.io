---
title: "gh-codespace-view(1)"
name: "gh-codespace-view"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-view/"
description: "gh-codespace-view – View details about a codespace"
---

<p>gh-codespace-view – View details about a codespace</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace view [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--codespace</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the codespace  </dd> 
<dt><b>-q</b>, <b>--jq</b> <b>&lt;expression&gt;</b></dt> 
<dd>Filter JSON output using a jq expression  </dd> 
<dt><b>--json</b> <b>&lt;fields&gt;</b></dt> 
<dd>Output JSON with the specified fields  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository name (user/repo)  </dd> 
<dt><b>--repo-owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository owner (username or org)  </dd> 
<dt><b>-t</b>, <b>--template</b> <b>&lt;string&gt;</b></dt> 
<dd>Format JSON output using a Go template; see &quot;gh help formatting&quot;   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># select a codespace from a list of all codespaces you own
$ gh cs view	
# view the details of a specific codespace
$ gh cs view -c codespace-name-12345
# view the list of all available fields for a codespace
$ gh cs view --json
# view specific fields for a codespace
$ gh cs view --json displayName,machineDisplayName,state
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-codespace(1)</b></p>
