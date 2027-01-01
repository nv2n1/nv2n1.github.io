---
title: "gh-cache-delete(1)"
name: "gh-cache-delete"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-cache-delete/"
description: "gh-cache-delete – Delete Github Actions caches"
---

<p>gh-cache-delete – Delete Github Actions caches</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh cache delete [&lt;cache-id&gt;| &lt;cache-key&gt; | --all] [flags]</code></pre><h2>DESCRIPTION</h2>
<pre>	Delete Github Actions caches.
	Deletion requires authorization with the &quot;repo&quot; scope.
</pre>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Delete all caches   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Delete a cache by id
$ gh cache delete 1234
# Delete a cache by key
$ gh cache delete cache-key
# Delete a cache by id in a specific repo
$ gh cache delete 1234 --repo cli/cli
# Delete all caches
$ gh cache delete --all
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-cache(1)</b></p>
