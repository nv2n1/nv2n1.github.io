---
title: "JE::Null(3)"
name: "je-null"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-null/"
description: "JE::Null – JavaScript null value"
---

<p>JE::Null – JavaScript null value</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE;
  $j = new JE;
  $js_null = $j-&gt;null;
  $js_null-&gt;value; # undef</code></pre><h2>DESCRIPTION</h2>
<p>This class implements the JavaScript &quot;null&quot; type. There really isn't much to it.</p>
<p>Null stringifies to 'null', numifies to 0, and is false as a boolean.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>JE</dt> 
 
<dt>JE::Types</dt> 
 
<dt>JE::Undefined</dt> 

</dl>
