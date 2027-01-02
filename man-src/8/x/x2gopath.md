---
title: "x2gopath(8)"
name: "x2gopath"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gopath/"
description: "x2gopath – Show X2Go Server installation paths"
---

<p>x2gopath - Show X2Go Server installation paths</p> <h2>Synopsis</h2>
<pre><code>x2gopath {base|lib|libexec|share}</code></pre><h2>Description</h2>
<p><b>x2gopath</b> displays the paths of the selected X2Go installation directory.</p>
<dl> 
<dt><b>base</b></dt> 
<dd>The prefix under which X2Go was installed. This is generally <b>/usr</b> or <b>/usr/local</b>.</dd> 
<dt><b>lib</b></dt> 
<dd>The location of X2Go architecture-dependent parts (e.g. libraries, but also Perl modules).</dd> 
<dt><b>libexec</b></dt> 
<dd>The location of private X2Go binaries.</dd> 
<dt><b>share</b></dt> 
<dd>The location of X2Go's data files.</dd>
</dl>
