---
title: "ostree-rev-parse(1)"
name: "ostree-rev-parse"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-rev-parse/"
description: "ostree-rev-parse – Output the target of a rev"
---

<p>ostree-rev-parse – Output the target of a rev</p> <h2>SYNOPSIS</h2>
<pre><code>ostree rev-parse {REV} {PATH}</code></pre><h2>OPTIONS</h2>
<p><b>--single</b>, <b>-S</b></p>
<p>If the repository has exactly one commit, then print it; any other case will result in an error.</p> <h2>DESCRIPTION</h2>
<p>Given a REV, outputs the checksum of the latest commit of that revision.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree rev-parse my-branch</b></p>
 <pre>        ce19c41036cc45e49b0cecf6b157523c2105c4de1ce30101def1f759daafcc3e</pre>
