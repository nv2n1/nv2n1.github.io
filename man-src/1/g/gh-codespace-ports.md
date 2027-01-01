---
title: "gh-codespace-ports(1)"
name: "gh-codespace-ports"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-ports/"
description: "gh-codespace-ports – List ports in a codespace"
---

<p>gh-codespace-ports – List ports in a codespace</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace ports [flags]</code></pre><h2>AVAILABLE COMMANDS</h2>
<dl> 
<dt><b>gh-codespace-ports-forward(1)</b></dt> 
<dd>Forward ports  </dd> 
<dt><b>gh-codespace-ports-visibility(1)</b></dt> 
<dd>Change the visibility of the forwarded port   </dd>
</dl> <h2>OPTIONS</h2>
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
</dl> <h2>SEE ALSO</h2>
<p><b>gh-codespace(1)</b></p>
