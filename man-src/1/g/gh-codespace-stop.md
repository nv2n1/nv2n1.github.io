---
title: "gh-codespace-stop(1)"
name: "gh-codespace-stop"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-stop/"
description: "gh-codespace-stop – Stop a running codespace"
---

<p>gh-codespace-stop – Stop a running codespace</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace stop [flags]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--codespace</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the codespace  </dd> 
<dt><b>-o</b>, <b>--org</b> <b>&lt;login&gt;</b></dt> 
<dd>The login handle of the organization (admin-only)  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository name (user/repo)  </dd> 
<dt><b>--repo-owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository owner (username or org)  </dd> 
<dt><b>-u</b>, <b>--user</b> <b>&lt;username&gt;</b></dt> 
<dd>The username to stop codespace for (used with --org)   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-codespace(1)</b></p>
