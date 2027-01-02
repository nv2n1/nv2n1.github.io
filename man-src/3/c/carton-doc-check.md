---
title: "Carton::Doc::Check(3)"
name: "carton-doc-check"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carton-doc-check/"
description: "Carton::Doc::Check – Check if your cpanfile and local environment are in sync"
---

<p>Carton::Doc::Check – Check if your cpanfile and local environment are in sync</p> <h2>SYNOPSIS</h2>
<pre><code>  carton check</code></pre><h2>DESCRIPTION</h2>
<p>This command checks the consistency between your &quot;cpanfile&quot;, &quot;cpanfile.snapshot&quot; and the local environment.</p> <h3>MISSING MODULES</h3>
<p>If one or more of the modules specified in your <i>cpanfile</i> are not found in your snapshot, &quot;carton check&quot; will warn you about this:</p>

<pre>  $ carton check
  Following dependencies are not satisfied.
    JSON has version 2.51. Needs 2.52
  Run `carton install` to install them.
</pre>
<p>You can run &quot;carton install&quot; again to reinstall these missing dependencies.</p>
