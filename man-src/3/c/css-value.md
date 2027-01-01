---
title: "CSS::Value(3)"
name: "css-value"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-value/"
description: "CSS::Value – A property value in a CSS object tree"
---

<p>CSS::Value – A property value in a CSS object tree</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS;</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a property value in a CSS object tree. Read the CSS.pm pod for information about the CSS object tree.</p> <h2>METHODS</h2> <h3>CONSTRUCTORS</h3>
<dl> 
<dt>new() or &quot;new( { ..options.. } )&quot;</dt> 
<dd>This constructor returns a new &quot;CSS::Value&quot; object, with an optional hash of options.  <pre>  value         value string
  adaptor       adaptor to use for serialization
    </pre> </dd>
</dl> <h3>ACCESSORS</h3>
<dl> 
<dt>to_string()</dt> 
<dd>This method is used to serialize the value.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2003-2004, Cal Henderson &lt;cal@iamcal.com&gt;</p> <h2>SEE ALSO</h2>
<p>CSS, http://www.w3.org/TR/REC-CSS1</p>
