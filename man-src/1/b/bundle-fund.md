---
title: "bundle-fund(1)"
name: "bundle-fund"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-fund/"
description: "bundle-fund – Lists information about gems seeking funding assistance"
---

<p><b>bundle-fund</b> - Lists information about gems seeking funding assistance</p> <h2>SYNOPSIS</h2>
<pre><code>bundle fund [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>bundle fund</b> lists information about gems seeking funding assistance.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--group=&lt;list&gt;</b>, <b>-g=&lt;list&gt;</b></dt> 
<dd>Fetch funding information for a specific group.</dd>
</dl> <h2>EXAMPLES</h2>
<pre># Lists funding information for all gems
bundle fund
# Lists funding information for a specific group
bundle fund --group=security</pre>
