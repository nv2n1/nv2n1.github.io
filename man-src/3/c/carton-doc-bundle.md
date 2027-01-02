---
title: "Carton::Doc::Bundle(3)"
name: "carton-doc-bundle"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carton-doc-bundle/"
description: "Carton::Doc::Bundle – Bundle cached tarballs in vendor/cache"
---

<p>Carton::Doc::Bundle – Bundle cached tarballs in vendor/cache</p> <h2>SYNOPSIS</h2>
<pre><code>  carton bundle</code></pre><h2>DESCRIPTION</h2>
<p>This command bundles cached tarballs into &quot;vendor/cache&quot; directory. These tarballs have been cached in &quot;local/cache&quot; while resolving dependencies in the snapshot file.snapshot.</p>
<p>Bundled modules can be committed to a version control system, or transferred to another host with scp/rsync etc. to install with either &quot;carton install --cached&quot;, or a plain cpanm command with:</p>

<pre>  cpanm --from file://$PWD/vendor/cache -L local --installdeps .
</pre>
