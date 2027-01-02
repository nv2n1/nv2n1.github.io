---
title: "Catmandu::Fix::template(3)"
name: "catmandu-fix-template"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-template/"
description: "Catmandu::Fix::template – add a value to the record based on a template"
---

<p>Catmandu::Fix::template – add a value to the record based on a template</p> <h2>SYNOPSIS</h2>
<pre><code>   # Your record contains:
   #
   #  name: John
   #  age: 44
   template(message,"Mr [%name%] is [%age%] years old")
   # Result:
   #
   #  name: John
   #  age: 44
   #  message: Mr John is 44  years old</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix, Template</p>
