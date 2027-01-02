---
title: "bundle-open(1)"
name: "bundle-open"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bundle-open/"
description: "bundle-open – Opens the source directory for a gem in your bundle"
---

<p><b>bundle-open</b> - Opens the source directory for a gem in your bundle</p> <h2>SYNOPSIS</h2>
<pre><code>bundle open [GEM] [--path=PATH]</code></pre><h2>DESCRIPTION</h2>
<p>Opens the source directory of the provided GEM in your editor.</p>
<p>For this to work the <b>EDITOR</b> or <b>BUNDLER_EDITOR</b> environment variable has to be set.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>bundle open 'rack'</pre> </dd> 
 

</dl>
<p>Will open the source directory for the 'rack' gem in your bundle.</p>
<dl> 
 
<dd> <pre>bundle open 'rack' --path 'README.md'</pre> </dd> 
 

</dl>
<p>Will open the README.md file of the 'rack' gem source in your bundle.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--path[=PATH]</b></dt> 
<dd>Specify GEM source relative path to open.  </dd>
</dl>
