---
title: "CSS::Property(3)"
name: "css-property"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-property/"
description: "CSS::Property – A property in a CSS object tree"
---

<p>CSS::Property – A property in a CSS object tree</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS;</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a property in a CSS object tree. Read the CSS.pm pod for information about the CSS object tree.</p> <h2>METHODS</h2> <h3>CONSTRUCTORS</h3>
<dl> 
<dt>new() or &quot;new( { ..options.. } )&quot;</dt> 
<dd>This constructor returns a new &quot;CSS::Property&quot; object, with an optional hash of options.  <pre>  property      property name (as string)
  value         simple value string
  adaptor       adaptor to use for serialization
    </pre> <p>If the &quot;value&quot; option is passed, a &quot;CSS::Value&quot; object is automatically created and added to the object's values list.</p> </dd>
</dl> <h3>ACCESSORS</h3>
<dl> 
<dt>set_adaptor( 'CSS::Adaptor::Foo' )</dt> 
<dd>This method sets the current adaptor for the object.</dd> 
<dt>values()</dt> 
<dd>This method is used to serialize the property's values, using the current adaptor. It returns a string which comes from the adaptor's output_values() method.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2003-2004, Cal Henderson &lt;cal@iamcal.com&gt;</p> <h2>SEE ALSO</h2>
<p>CSS, http://www.w3.org/TR/REC-CSS1</p>
