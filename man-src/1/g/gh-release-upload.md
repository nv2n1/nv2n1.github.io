---
title: "gh-release-upload(1)"
name: "gh-release-upload"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-release-upload/"
description: "gh-release-upload – Upload assets to a release"
---

<p>gh-release-upload – Upload assets to a release</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh release upload &lt;tag&gt; &lt;files&gt;... [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Upload asset files to a GitHub Release.</p>

<p>To define a display label for an asset, append text starting with <b>#</b> after the file name.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--clobber</b></dt> 
<dd>Overwrite existing assets of the same name   </dd>
</dl> <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<dl> 
<dt><b>-R</b>, <b>--repo</b> <b>&lt;[HOST/]OWNER/REPO&gt;</b></dt> 
<dd>Select another repository using the [HOST/]OWNER/REPO format   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-release(1)</b></p>
