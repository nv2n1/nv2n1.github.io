---
title: "Carton::Doc::Fatpack(3)"
name: "carton-doc-fatpack"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carton-doc-fatpack/"
description: "Carton::Doc::Fatpack – Fatpack carton executable into vendor/bin"
---

<p>Carton::Doc::Fatpack – Fatpack carton executable into vendor/bin</p> <h2>SYNOPSIS</h2>
<pre><code>  carton fatpack</code></pre><h2>DESCRIPTION</h2>
<p><b>WARNING</b>: It is known for this command to create an executable that is not sufficient to run standalone in some environments, especially when local::lib is enabled. It is recommended to use the standard &quot;cpanm&quot; command to install bundle created by &quot;carton bundle&quot; command. See &quot;carton -h bundle&quot; for more details.</p>
<p>This command creates a fatpack executable of &quot;carton&quot; in &quot;vendor/bin&quot; directory, so that it can be used to bootstrap deployment process, combined with &quot;carton bundle&quot; and &quot;carton install --cached&quot;.</p>
