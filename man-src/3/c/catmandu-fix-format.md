---
title: "Catmandu::Fix::format(3)"
name: "catmandu-fix-format"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-format/"
description: "Catmandu::Fix::format – replace the value with a formatted (sprintf-like) version"
---

<p>Catmandu::Fix::format – replace the value with a formatted (sprintf-like) version</p> <h2>SYNOPSIS</h2>
<pre><code>   # e.g. number: 41
   format(number,"%-10.10d") # number =&gt; "0000000041"
   # e.g. numbers: 
   #         - 41
   #         - 15
   format(number,"%-10.10d %-5.5d") # numbers =&gt; "0000000041 00015"
   # e.g. hash:
   #        name: Albert
   format(name,"%-10s: %s") # hash: "name      : Albert"
   # e.g. array:
   #         - 1
   format(array,"%d %d %d") # Fails! The array contains only one value, but you request 3 values 
   # Test first if the array contains 3 values
   if exists(array.2)
     format(array,"%d %d %d")
   end</code></pre><h2>DESCRIPTION</h2>
<p>Create a string formatted by the usual printf conventions of the C library function sprintf. See &lt;http://perldoc.perl.org/functions/sprintf.html&gt; for a complete description.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix , sprintf</p>
