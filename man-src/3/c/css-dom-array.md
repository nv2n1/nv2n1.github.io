---
title: "CSS::DOM::Array(3)"
name: "css-dom-array"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-array/"
description: "CSS::DOM::Array – Array class for CSS::DOM"
---

<p>CSS::DOM::Array – Array class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM::Array;
  
  $array = new CSS::DOM::Array 'this', 'that';
  @$array;
  $array-&gt;[0];
  # etc.
  $array-&gt;length;
  $array-&gt;item(0);</code></pre><h2>DESCRIPTION</h2>
<p>This module serves as a base class for array-like objects required by CSS::DOM.</p>
<p>A CSS::DOM::Array object is simply a blessed array reference. You can use it as an array directly, or use the methods below.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<pre>  $array = new CSS::DOM::Array;
</pre>
<p>Creates a new blessed array.</p> <h3>Object Methods</h3>
<dl> 
<dt>length</dt> 
<dd>Returns the length of the array.</dd> 
<dt>item ( $index)</dt> 
<dd>Returns the array element at the given $index.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::RuleList</p>
<p>CSS::DOM::StyleSheetList</p>
<p>CSS::DOM::MediaList</p>
