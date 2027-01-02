---
title: "Carton::Doc::Upgrading(3)"
name: "carton-doc-upgrading"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carton-doc-upgrading/"
description: "Carton::Doc::Upgrading – Upgrading document"
---

<p>Carton::Doc::Upgrading – Upgrading document</p> <h2>UPGRADING</h2>
<p>Carton adds, changes and deprecates some features between major releases in backward incompatible ways. Here's the list of major changes between versions. See &quot;Changes&quot; file for more details.</p> <h3>v0.9 to v1.0</h3>
<ul> <li>&quot;carton exec -Ilib&quot; is deprecated. You must pass the optional include path to perl interpreter in the normal way, like:  <pre>  carton exec perl -Ilib myscript
    </pre> <p>Or make your script to take its own &quot;-I&quot; option, like many command line launcher does (i.e. plackup, prove)</p>  <pre>  carton exec plackup -Ilib myapp.psgi
    </pre> </li> <li>&quot;carton.lock&quot; is now &quot;cpanfile.snapshot&quot;. Its name and file format has been changed. There's no automatic migration, but you can do:  <pre>  # run with Carton v0.9.64
  &gt; carton install
  # upgrade to Carton v1.0
  &gt; cpanm Carton
  &gt; carton install
  &gt; git add cpanfile.snapshot
  &gt; git rm carton.lock
    </pre> <p>This process will most likely preserve modules in your local library.</p> </li> <li>cpanfile is now a requirement, and extracting requirements from build files (&quot;Makefile.PL&quot;, &quot;Build.PL&quot;) is not supported.</li>
</ul>
