---
title: "CSS::DOM::Value::List(3)"
name: "css-dom-value-list"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-value-list/"
description: "CSS::DOM::Value::List – CSSValueList class for CSS::DOM"
---

<p>CSS::DOM::Value::List – CSSValueList class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  # ...</code></pre><h2>DESCRIPTION</h2>
<p>This module implements objects that represent CSS list property values. It implements the DOM CSSValueList interface.</p>
<p>You can access the individual elements of the list using the &quot;item&quot; and &quot;length&quot; methods, or by using it as an array ref.</p> <h2>METHODS</h2>
<p>If you need the constructor, it's below the object methods. Normally you would get an object via CSS::DOM::Style's &quot;getPropertyCSSValue&quot; method.</p> <h3>CSSValue Interface</h3>
<dl> 
<dt>cssText</dt> 
<dd>Returns a string representation of the attribute. Pass an argument to set it.</dd> 
<dt>cssValueType</dt> 
<dd>Returns &quot;CSS::DOM::Value::CSS_PRIMITIVE_VALUE&quot;.</dd>
</dl> <h3>CSSValueList Interface</h3>
<dl> 
<dt>item</dt> 
<dd>Returns the 'primitive' value at the given index.</dd> 
<dt>length</dt> 
<dd>Returns the number of values in the list.</dd>
</dl> <h3>Constructor</h3>
<p>You probably don't need to call this, but here it is anyway:</p>

<pre>  $val = new CSS::DOM::Value::List:: %args;
</pre>
<p>The hash-style arguments are as follows. Only &quot;values&quot; is required.</p>
<dl> 
<dt>values</dt> 
<dd>This must be an array ref containing the individual values to be stored in the list. The individual elements can be value objects or array refs of arguments to pass to &quot;new CSS::DOM::Value::Primitive&quot;. E.g.,  <pre> [
     [type =&gt; CSS_PX, value =&gt; 20],
     [type =&gt; CSS_PERCENTAGE, value =&gt; 50],
     [type =&gt; CSS_PERCENTAGE, value =&gt; 50],
     [type =&gt; CSS_PX, value =&gt; 50],
 ]
    </pre> </dd> 
<dt>css</dt> 
<dd>CSS code used for serialisation. This will make reading &quot;cssText&quot; faster at least until the value is modified.</dd> 
<dt>separator</dt> 
<dd>The value separator used in serialisation. This is usually ' ' or ', '. An empty string or &quot;undef&quot; is treated as a space.</dd> 
<dt>owner</dt> 
<dd>The style object that owns this value; if this is omitted, then the value is read-only. The value object holds a weak reference to the owner.</dd> 
<dt>property</dt> 
<dd>The name of the CSS property to which this value belongs. &quot;cssText&quot; uses this to determine how to parse text passed to it. This does not apply to the sub-values of colours, counters and rects, but it <i>does</i> apply to individual elements of a list value.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Value</p>
<p>CSS::DOM::Value::Primitive</p>
<p>CSS::DOM::Style</p>
