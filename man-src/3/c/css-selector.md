---
title: "CSS::Selector(3)"
name: "css-selector"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-selector/"
description: "CSS::Selector – A selector in a CSS object tree"
---

<p>CSS::Selector – A selector in a CSS object tree</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS;</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a selector in a CSS object tree. Read the CSS.pm pod for information about the CSS object tree.</p> <h2>METHODS</h2> <h3>CONSTRUCTORS</h3>
<dl> 
<dt>new() or &quot;new( { ..options.. } )&quot;</dt> 
<dd>This constructor returns a new &quot;CSS::Selector&quot; object, with an optional hash of options.  <pre>  name          selector name (as string)
  adaptor       adaptor to use for serialization
    </pre> </dd>
</dl> <h3>ACCESSORS</h3>
<dl> 
<dt>set_adaptor( 'CSS::Adaptor::Foo' )</dt> 
<dd>This method sets the current adaptor for the object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2003-2004, Cal Henderson &lt;cal@iamcal.com&gt;</p> <h2>SEE ALSO</h2>
<p>CSS, http://www.w3.org/TR/REC-CSS1</p>
