---
title: "kiwi::result::list(8)"
name: "kiwi-result-list"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kiwi-result-list/"
description: "kiwi::result::list – List build results"
---

<p>kiwi::result::list – List build results</p> <h2>SYNOPSIS</h2>
<pre><code>kiwi-ng [global options] service &lt;command&gt; [&lt;args&gt;]
kiwi-ng result list -h | --help
kiwi-ng result list --target-dir=&lt;directory&gt;
kiwi-ng result list help</code></pre><h2>DESCRIPTION</h2>
<p>Lists build results from a previous build or create command. During multiple image builds with the same target directory, the build result information is overwritten every time you build an image. This means that the build result list is valid for the last build only.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--target-dir<b>=</b></b><i><b>&lt;directory&gt;</b></i></dt> 
<dd>Directory containing the KIWI NG build results.</dd>
</dl><h2>Author</h2>
<p>Marcus Schäfer</p> <h2>Copyright</h2>
<p>2020-2026, Marcus Schäfer</p>
