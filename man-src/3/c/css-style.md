---
title: "CSS::Style(3)"
name: "css-style"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-style/"
description: "CSS::Style – A ruleset in a CSS object tree"
---

<p>CSS::Style – A ruleset in a CSS object tree</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS;</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a ruleset in a CSS object tree. Read the CSS.pm pod for information about the CSS object tree.</p> <h2>METHODS</h2> <h3>CONSTRUCTORS</h3>
<dl> 
<dt>new() or &quot;new( { ..options.. } )&quot;</dt> 
<dd>This constructor returns a new &quot;CSS::Style&quot; object, with an optional hash of options.  <pre>  adaptor       adaptor to use for serialization
    </pre> </dd>
</dl> <h3>ACCESSORS</h3>
<dl> 
<dt>add_selector( $selector )</dt> 
<dd>This method adds a selector to the selector list for the object. $selector is a reference to a CSS::Selector object.</dd> 
<dt>add_property( $property )</dt> 
<dd>This method adds a selector to the property list for the object. $property is a reference to a CSS::Property object.</dd> 
<dt>set_adaptor( 'CSS::Adaptor::Foo' )</dt> 
<dd>This method sets the current adaptor for the object.</dd> 
<dt>selectors()</dt> 
<dd>This method is used to serialize the ruleset's selectors, using the current adaptor. It returns a string which come from the adaptor's output_selectors() method.</dd> 
<dt>properties()</dt> 
<dd>This method is used to serialize the ruleset's properties, using the current adaptor. It returns a string which come from the adaptor's output_properties() method.</dd> 
<dt>to_string()</dt> 
<dd>This method is used to serialize the ruleset, using the current adaptor. It returns a string which comes from the adaptor's <b>output_rules()</b> method.</dd> 
<dt>get_property_by_name( 'property_name' )</dt> 
<dd>Returns the first CSS::Property object with the specified name. Returns zero on failure.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2003-2004, Cal Henderson &lt;cal@iamcal.com&gt;</p> <h2>SEE ALSO</h2>
<p>CSS, http://www.w3.org/TR/REC-CSS1</p>
