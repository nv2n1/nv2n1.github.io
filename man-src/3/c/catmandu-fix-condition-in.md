---
title: "Catmandu::Fix::Condition::in(3)"
name: "catmandu-fix-condition-in"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-in/"
description: "Catmandu::Fix::Condition::in – only execute fixes the data in one path is contained in another"
---

<p>Catmandu::Fix::Condition::in – only execute fixes the data in one path is contained in another</p> <h2>SYNOPSIS</h2>
<pre><code>   #-------------------------------------------------------------------
   # Compare single values
   # foo =&gt; 42 , bar =&gt; 42 =&gt; in(foo,bar) -&gt; true
   if in(foo,bar)
      add_field(forty_two,ok)
   end
   
   # When comparing single values to an array: test if the value is 
   # contained in the array  
   # foo =&gt; 1 , bar =&gt; [3,2,1]  =&gt; in(foo,bar) -&gt; true
   if in(foo,bar)
      add_field(test,ok)
   end
   # foo =&gt; 42 , bar =&gt; [1,2,3] =&gt; in(foo,bar) -&gt; false
   unless in(foo,bar)
      add_field(test,ok)
   end
   # In the following examples we'll write in pseudo code the true/false
   # values of some 'in()' comparissons
   # scalars vs arrays - check if the value is in the array
   foo: 42 , bar: [1,2,3]                   in(foo,bar) -&gt; false
   foo: 1  , bar: [1,2,3]                   in(foo,bar) -&gt; true
   # scalars vs hashes - check if the key is in the hash
   foo: name , bar: { name =&gt; 'Patrick' }           in(foo,bar) -&gt; true
   foo: name , bar: { deep =&gt; {name =&gt; 'Nicolas'}}  in(foo,bar) -&gt; false
   # array vs array - check if the contents is equal
   foo: [1,2] , bar: [1,2]                  in(foo,bar) -&gt; true
   foo: [1,2] , bar: [1,2,3]                in(foo,bar) -&gt; false
   foo: [1,2] , bar: [[1,2],3]              in(foo,bar) -&gt; false</code></pre><h2>STATUS</h2>
<p>Be aware this function is experimental in many perl versions</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
