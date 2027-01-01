---
title: "gh-codespace-rebuild(1)"
name: "gh-codespace-rebuild"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-codespace-rebuild/"
description: "gh-codespace-rebuild – Rebuild a codespace"
---

<p>gh-codespace-rebuild – Rebuild a codespace</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh codespace rebuild [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Rebuilding recreates your codespace. Your code and any current changes will be preserved. Your codespace will be rebuilt using your working directory's dev container. A full rebuild also removes cached Docker images.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--codespace</b> <b>&lt;string&gt;</b></dt> 
<dd>Name of the codespace  </dd> 
<dt><b>--full</b></dt> 
<dd>perform a full rebuild  </dd> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository name (user/repo)  </dd> 
<dt><b>--repo-owner</b> <b>&lt;string&gt;</b></dt> 
<dd>Filter codespace selection by repository owner (username or org)   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-codespace(1)</b></p>
