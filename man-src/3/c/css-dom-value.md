---
title: "CSS::DOM::Value(3)"
name: "css-dom-value"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-value/"
description: "CSS::DOM::Value – CSSValue class for CSS::DOM"
---

<p>CSS::DOM::Value – CSSValue class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  # ...</code></pre><h2>DESCRIPTION</h2>
<p>This module implements objects that represent CSS property values. It implements the DOM CSSValue interface.</p>
<p>This class is used only for custom values (neither primitive values nor lists) and the special 'inherit' value.</p> <h2>METHODS</h2> <h3>Object Methods</h3>
<dl> 
<dt>cssText</dt> 
<dd>Returns a string representation of the attribute. Pass an argument to set it.</dd> 
<dt>cssValueType</dt> 
<dd>Returns one of the constants below.</dd>
</dl> <h3>Constructor</h3>
<p>You probably don't need to call this, but here it is anyway:</p>

<pre>  $val = new CSS::DOM::Value %arguments;
</pre>
<p>The hash-style %arguments are as follows:</p>
<dl> 
<dt>type</dt> 
<dd>&quot;CSS_INHERIT&quot; or &quot;CSS_CUSTOM&quot;</dd> 
<dt>css</dt> 
<dd>A string of CSS code. This is only used when &quot;TYPE&quot; is &quot;CSS_CUSTOM&quot;.</dd> 
<dt>owner</dt> 
<dd>The style object that owns this value; if this is omitted, then the value is read-only. The value object holds a weak reference to the owner.</dd> 
<dt>property</dt> 
<dd>The name of the CSS property to which this value belongs. &quot;cssText&quot; uses this to determine how to parse text passed to it.</dd>
</dl> <h2>CONSTANTS</h2>
<p>The following constants can be imported with &quot;use CSS::DOM::Value ':all'&quot;. They represent the type of CSS value.</p>
<dl> 
<dt>CSS_INHERIT (0)</dt> 
 
<dt>CSS_PRIMITIVE_VALUE (1)</dt> 
 
<dt>CSS_VALUE_LIST (2)</dt> 
 
<dt>CSS_CUSTOM (3)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Value::Primitive</p>
<p>CSS::DOM::Value::List</p>
<p>CSS::DOM::Style</p>
