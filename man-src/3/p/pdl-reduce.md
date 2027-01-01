---
title: "PDL::Reduce(3)"
name: "pdl-reduce"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-reduce/"
description: "PDL::Reduce – a \"reduce\" function for PDL"
---

<p>PDL::Reduce -- a &quot;reduce&quot; function for PDL</p> <h2>DESCRIPTION</h2>
<p>Many languages have a &quot;reduce&quot; function used to reduce the rank of an N-D array by one. It works by applying a selected operation along a specified dimension. This module implements such a function for PDL by providing a simplified interface to the existing projection functions (e.g. &quot;sumover&quot;, &quot;maximum&quot;, &quot;average&quot;, etc).</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Reduce;
 $x = sequence 5,5;
 # reduce by adding all
 # elements along 2nd dimension
 $y = $x-&gt;reduce('add',1);
 @ops = $x-&gt;canreduce; # return a list of all allowed operations</code></pre><h2>FUNCTIONS</h2> <h3>reduce</h3>
<p>reduce dimension of ndarray by one by applying an operation along the specified dimension</p>

<pre> $x = sequence 5,5;
 # reduce by adding all
 # elements along 2nd dimension
 $y = $x-&gt;reduce('add',1);
 $y = $x-&gt;reduce('plus',1);
 $y = $x-&gt;reduce('+',1);     # three ways to do the same thing
</pre>
<p>[ As an aside: if you are familiar with broadcasting you will see that this is actually the same as</p>

<pre> $y = $x-&gt;mv(1,0)-&gt;sumover
</pre>
<p>]</p>
<p>NOTE: You should quote the name of the operation (1st arg) that you want &quot;reduce&quot; to perform. This is important since some of the names are identical to the names of the actual PDL functions which might be imported into your namespace. And you definitely want a string as argument, not a function invocation! For example, this will probably fail:</p>

<pre>  $y = $x-&gt;reduce(avg,1); # gives an error from invocation of 'avg'
</pre>
<p>Rather use</p>

<pre>  $y = $x-&gt;reduce('avg',1);
</pre>
<p>&quot;reduce&quot; provides a simple and unified interface to the <i>projection</i> functions and makes people coming from other data/array languages hopefully feel more at home.</p>

<pre> $result = $pdl-&gt;reduce($operation [,@dims]);
</pre>
<p>&quot;reduce&quot; applies the named operation along the specified dimension(s) reducing the input ndarray dimension by as many dimensions as supplied as arguments. If the dimension(s) argument is omitted the operation is applied along the first dimension. To get a list of valid operations see &quot;canreduce&quot;.</p>
<p>NOTE - new power user feature: you can now supply a code reference as operation to reduce with.</p>

<pre>  # reduce by summing over dims 0 and 2
  $result = $pdl-&gt;reduce(\&amp;sumover, 0, 2);
</pre>
<p>It is your responsibility to ensure that this is indeed a PDL projection operation that turns vectors into scalars! You have been warned.</p> <h3>canreduce</h3>
<p>return list of valid named &quot;reduce&quot; operations Some common operations can be accessed using a number of names, e.g. '+', &quot;add&quot; and &quot;plus&quot; all sum the elements along the chosen dimension.</p>

<pre>  @ops = PDL-&gt;canreduce;
</pre>
<p>This list is useful if you want to make sure which operations can be used with &quot;reduce&quot;.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2000 Christian Soeller (c.soeller@auckland.ac.nz). All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
