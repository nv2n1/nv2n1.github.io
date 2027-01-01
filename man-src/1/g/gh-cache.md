---
title: "gh-cache(1)"
name: "gh-cache"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-cache/"
description: "gh-cache – Manage Github Actions caches"
---

<p>gh-cache – Manage Github Actions caches</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh cache &lt;command&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Work with Github Actions caches.</p>

 <h2>AVAILABLE COMMANDS</h2>
<dl> 
<dt><b>gh-cache-delete(1)</b></dt> 
<dd>Delete Github Actions caches  </dd> 
<dt><b>gh-cache-list(1)</b></dt> 
<dd>List Github Actions caches   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh cache list
$ gh cache delete --all
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh(1)</b></p>
