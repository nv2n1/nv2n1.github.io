---
title: "os-autoinst-generate-needle-preview(1)"
name: "os-autoinst-generate-needle-preview"
section: "1"
letter: "o"
url: "/docs/linux/man/1-os-autoinst-generate-needle-preview/"
description: "os-autoinst-generate-needle-preview – generate an .svg file with the needle information as an overlay"
---

<p>os-autoinst-generate-needle-preview – generate an .svg file with the needle information as an overlay</p> <h2>SYNOPSIS</h2>
<p>Use a list of files (using stdin or arguments):</p><pre><code>  ls -1 *.json | os-autoinst-generate-needle-preview -
  os-autoinst-generate-needle-preview *.json</code></pre><p>Look for a specific tag:</p><pre><code>  grep "DESKTOP-gnome" -l *.json | os-autoinst-generate-needle-preview -</code></pre>
