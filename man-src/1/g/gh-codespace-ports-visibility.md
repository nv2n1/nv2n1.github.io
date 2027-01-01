---
title: "gh-codespace-ports-visibility(1)"
name: "gh-codespace-ports-visibility"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-ports-visibility/"
description: "gh-codespace-ports-visibility – Change the visibility of the forwarded port"
---

<p>gh-codespace-ports-visibility – Change the visibility of the forwarded port</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace ports visibility &lt;port&gt;:{public|private|org}... [flags]</code></pre><h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-c</b>, <b>--codespace</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the codespace  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository name (user/repo)  </dd> 
<dt><b>--repo-owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository owner (username or org)   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>gh codespace ports visibility 80:org 3000:private 8000:public
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-codespace-ports(1)</b></p>
