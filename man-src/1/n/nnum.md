---
title: "nnum(1)"
name: "nnum"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nnum/"
description: "nnum – print a series of integers, floats, or function values"
---

<p>nnum – print a series of integers, floats, or function values</p> <h2>SYNOPSIS</h2>
<pre><code>nnum &lt;begin&gt; &lt;end&gt; [&lt;step&gt;] [&lt;func&gt;] [&lt;print_fmt&gt;]
nnum &lt;number&gt;</code></pre><h2>DESCRIPTION</h2>
<p>nnum produces a series of integers, floats, or function values</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>a) nnum 100</dd> 
 
<dd>b) nnum 10 1 -1</dd> 
 
<dd>c) nnum 1 10 0.1 x &quot;N=%05.2f&quot;</dd> 
 
<dd>d) nnum -3.14 3.14 0.01 &quot;sin(x)&quot; &quot;sin(x)=%f at x=%f&quot;</dd> 
 
<dd>e) nnum -3.14 3.14 0.01 &quot;cos(x*x)&quot; &quot;%g %g&quot;</dd>
</dl>
<p>Remark: an user-defined function should have syntax conforming to 'awk'.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2007, 2009, 2011-2013 Dimitar Ivanov</p>
<p>License: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
