---
title: "pkgjs-depends(1)"
name: "pkgjs-depends"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgjs-depends/"
description: "pkgjs-depends – pkgjs-depends"
---

<p>pkgjs-depends – pkgjs-depends</p> <h2>SYNOPSIS</h2>
<pre><code>pkgjs-depends</code></pre><h2>DESCRIPTION</h2>
<p>Search recursively dependencies of the given module name (else use `package.json#name`) and displays:</p>
<dl> 
 
<dd>* related Debian packages (using apt-file) * missing modules</dd>
</dl> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b>: print this</p>
<dl> 
<dt><b>--dev</b>, <b>--development</b>: includes dev dependencies</dt> 
<dd>(for main package only, not dependencies)</dd>
</dl>
<p><b>--no-peer-dependencies</b>, <b>--npd</b>: don't include peer dependencies</p>
<p><b>--debug</b></p>
<p><b>-c</b>, <b>--checkversions</b>: verify that version matches</p>
<p><b>--nocache</b>: don't use local cache</p>
<p><b>--clearcache</b>: clear local cache</p>
<p><b>--limit</b>: recursion limit (default: 100)</p>
<p><b>--graph</b>, <b>-g</b>: display modules using a digraph of relations</p>
<p><b>--missing-graph</b>, <b>--mg</b>: display only missing modules using a digraph of relations</p>
<p><b>--no-progress</b>, <b>--np</b>: don't print progress bar</p>
