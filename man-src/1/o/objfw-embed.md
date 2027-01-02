---
title: "objfw-embed(1)"
name: "objfw-embed"
section: "1"
letter: "o"
url: "/docs/linux/man/1-objfw-embed/"
description: "objfw-embed – create source code to embed a file into a program"
---

<p>objfw-embed – create source code to embed a file into a program</p> <h2>SYNOPSIS</h2>
<pre><code>objfw-embed source_file filename output</code></pre><h2>DESCRIPTION</h2>
<p><b>objfw-embed</b> is a program which creates source code to embed a file into a program, which can then be accessed using the <b>embedded:</b> IRI scheme in ObjFW.</p> <h2>EXAMPLES</h2>
<p>Create the source file <b>logo.png.m</b> for the file <b>assets/logo.png</b>, which will be registered under the path <b>logo.png</b> so that it can be accessed under the IRI <b>embedded:logo.png</b>:</p>
<p>	objfw-embed assets/logo.png logo.png logo.png.m</p>
