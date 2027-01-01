---
title: "Catmandu::Fix::sort_field(3)"
name: "catmandu-fix-sort_field"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-sort_field/"
description: "Catmandu::Fix::sort_field – sort the values of an array"
---

<p>Catmandu::Fix::sort_field – sort the values of an array</p> <h2>SYNOPSIS</h2>
<pre><code>   # e.g. tags =&gt; ["foo", "bar","bar"]
   sort_field(tags) # tags =&gt;  ["bar","bar","foo"]
   sort_field(tags, uniq: 1) # tags =&gt;  ["bar","foo"]
   sort_field(tags, uniq: 1, reverse: 1) # tags =&gt;  ["foo","bar"]
   # e.g. nums =&gt; [ 100, 1 , 10]
   sort_field(nums, numeric: 1) # nums =&gt; [ 1, 10, 100]
   #push undefined values to the end of the list (default)
   #beware: reverse has no effect on this!
   sort_field(tags,undef_position: last)
   #push undefined values to the beginning of the list
   #beware: reverse has no effect on this!
   sort_field(tags,undef_position: first)
   #remove undefined values from the list
   sort_field(tags,undef_position: delete)</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
