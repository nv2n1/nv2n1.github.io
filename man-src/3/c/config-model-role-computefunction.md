---
title: "Config::Model::Role::ComputeFunction(3)"
name: "config-model-role-computefunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-role-computefunction/"
description: "Config::Model::Role::ComputeFunction – compute &index or &element functions"
---

<p>Config::Model::Role::ComputeFunction – compute &amp;index or &amp;element functions</p> <h2>VERSION</h2>
<p>version 2.166</p> <h2>SYNOPSIS</h2>
<pre><code> $value-&gt;eval_function('index');
 $value-&gt;eval_function('element');
 $value-&gt;eval_function('index','-');
 $value-&gt;eval_function('index','- -');
 $value-&gt;eval_function('index','-3');
 $value-&gt;compute_string('&amp;element(-)')
 $value-&gt;compute_string('&amp;index(- -)');</code></pre><h2>DESCRIPTION</h2>
<p>Role used to let a value object get the index or the element name of $self or of a node above.</p> <h2>METHODS</h2> <h3>eval_function</h3>
<p>Retrieve the index or the element name. Parameters are</p>

<pre> ( function_name , [ up  ])
</pre>
<dl> 
<dt>function_name</dt> 
<dd>&quot;element&quot; or &quot;index&quot;</dd> 
<dt>up</dt> 
<dd>Optional parameter to indicate how many level to go up before retrieving the index or element name. Each &quot;-&quot; is equivalent to a call to &quot;parent|Config::Model::Node/parent&quot;. Can be repeated dashes (&quot;&quot;-&quot;&quot;, &quot;&quot;- -&quot;&quot;, ...) or a dash with a multiplier (&quot;&quot;-&quot;&quot;, &quot;-2&quot;, ...). White spaces are ignored.</dd>
</dl> <h3>compute_string</h3>
<p>Perform a similar function as &quot;eval_function&quot; using a string where function names are extracted.</p>
<p>E.g. &quot;compute_string('&amp;element(-)')&quot; calls &quot;eval_function('element','-')&quot;</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2005-2022 by Dominique Dumont.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
