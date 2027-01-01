---
title: "Catmandu::Fix::vacuum(3)"
name: "catmandu-fix-vacuum"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-vacuum/"
description: "Catmandu::Fix::vacuum – delete all empty fields from your data"
---

<p>Catmandu::Fix::vacuum – delete all empty fields from your data</p> <h2>SYNOPSIS</h2>
<pre><code>   # Delete all the empty fields
   #
   # input:
   #
   # foo: ''
   # bar: []
   # relations: {}
   # test: 123
   #
   vacuum()
   
   # output:
   #
   # test: 123
   #</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
