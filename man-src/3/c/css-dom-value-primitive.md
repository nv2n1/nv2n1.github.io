---
title: "CSS::DOM::Value::Primitive(3)"
name: "css-dom-value-primitive"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-value-primitive/"
description: "CSS::DOM::Value::Primitive – CSSPrimitiveValue class for CSS::DOM"
---

<p>CSS::DOM::Value::Primitive – CSSPrimitiveValue class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  # ...</code></pre><h2>DESCRIPTION</h2>
<p>This module implements objects that represent CSS primitive property values (as opposed to lists). It implements the DOM CSSPrimitiveValue, Rect, and RGBColor interfaces.</p> <h2>METHODS</h2>
<p>If you need the constructor, it's below the object methods. Normally you would get an object via CSS::DOM::Style's &quot;getPropertyCSSValue&quot; method.</p> <h3>CSSValue Interface</h3>
<dl> 
<dt>cssText</dt> 
<dd>Returns a string representation of the attribute. Pass an argument to set it.</dd> 
<dt>cssValueType</dt> 
<dd>Returns &quot;CSS::DOM::Value::CSS_PRIMITIVE_VALUE&quot;.</dd>
</dl> <h3>CSSPrimitiveValue Interface</h3>
<dl> 
<dt>primitiveType</dt> 
<dd>Returns one of the &quot;CONSTANTS&quot; listed below.</dd> 
<dt>getFloatValue</dt> 
<dd>Returns a number if the value is numeric.</dd>
</dl>
<p>The rest have still to be implemented.</p> <h3>Rect Interface</h3>
<p>The four methods &quot;top&quot;, &quot;right&quot;, &quot;bottom&quot; and &quot;left&quot; each return another value object representing the individual value.</p> <h3>RGBColor Interface</h3>
<p>The four methods &quot;red&quot;, &quot;green&quot;, &quot;blue&quot; and &quot;alpha&quot; each return another value object representing the individual value.</p> <h3>Constructor</h3>
<p>You probably don't need to call this, but here it is anyway:</p>

<pre>  $val = new CSS::DOM::Value::Primitive:: %args;
</pre>
<p>The hash-style arguments are as follows. Only &quot;type&quot; and &quot;value&quot; are required.</p>
<dl> 
<dt>type</dt> 
<dd>One of the constants listed below under &quot;CONSTANTS&quot;</dd> 
<dt>value</dt> 
<dd>The data stored inside the value object. The format expected depends on the type. See below.</dd> 
<dt>css</dt> 
<dd>CSS code used for serialisation. This will make reading &quot;cssText&quot; faster at least until the value is modified.</dd> 
<dt>owner</dt> 
<dd>The style object that owns this value; if this is omitted, then the value is read-only. The value object holds a weak reference to the owner.</dd> 
<dt>property</dt> 
<dd>The name of the CSS property to which this value belongs. &quot;cssText&quot; uses this to determine how to parse text passed to it. This does not apply to the sub-values of colours, counters and rects, but it <i>does</i> apply to individual elements of a list value.</dd> 
<dt>index</dt> 
<dd>The index of this value within a list value (only applies to elements of a list, of course).</dd> 
<dt>format</dt> 
<dd>This is used by sub-values of colours and rects. It determines how assignment to &quot;cssText&quot; is handled. This uses the same syntax as the formats in CSS::DOM::PropertyParser.</dd>
</dl>
<p>Here are the formats for the &quot;value&quot; argument, which depend on the type:</p>
<dl> 
<dt>CSS_UNKNOWN</dt> 
<dd>A string of CSS code.</dd> 
<dt>CSS_NUMBER, CSS_PERCENTAGE</dt> 
<dd>A simple scalar containing a number.</dd> 
<dt>Standard Dimensions</dt> 
<dd>Also a simple scalar containing a number. <p>This applies to &quot;CSS_EMS&quot;, &quot;CSS_EXS&quot;, &quot;CSS_PX&quot;, &quot;CSS_CM&quot;, &quot;CSS_MM&quot;, &quot;CSS_IN&quot;, &quot;CSS_PT&quot;, &quot;CSS_PC&quot;, &quot;CSS_DEG&quot;, &quot;CSS_RAD&quot;, &quot;CSS_GRAD&quot;, &quot;CSS_MS&quot;, &quot;CSS_S&quot;, &quot;CSS_HZ&quot; and &quot;CSS_KHZ&quot;.</p> </dd> 
<dt>CSS_DIMENSION</dt> 
<dd>An array ref: &quot;[$number, $unit_text]&quot;</dd> 
<dt>CSS_STRING</dt> 
<dd>A simple scalar containing a string (not a CSS string literal; i.e., no quotes or escapes).</dd> 
<dt>CSS_URI</dt> 
<dd>The URL (not a CSS literal)</dd> 
<dt>CSS_IDENT</dt> 
<dd>A string (no escapes)</dd> 
<dt>CSS_ATTR</dt> 
<dd>A string containing the name of the attribute.</dd> 
<dt>CSS_COUNTER</dt> 
<dd>An array ref: &quot;[$name, $separator, $style]&quot; <p>$separator and $style may each be &quot;undef&quot;. If $separator is &quot;undef&quot;, the object represents a &quot;counter(...)&quot;. Otherwise it represents &quot;counters(...)&quot;.</p> </dd> 
<dt>CSS_RECT</dt> 
<dd>An array ref: &quot;[$top, $right, $bottom, $left]&quot; <p>The four elements are either CSSValue objects or array refs of arguments to be passed to the constructor. E.g.:</p>  <pre> [
     [type =&gt; CSS_PX, value =&gt; 20],
     [type =&gt; CSS_PERCENTAGE, value =&gt; 50],
     [type =&gt; CSS_PERCENTAGE, value =&gt; 50],
     [type =&gt; CSS_PX, value =&gt; 50],
 ]
    </pre> <p>When these array refs are converted to objects, the &quot;format&quot; argument is supplied automatically, so you do not need to include it here.</p> </dd> 
<dt>CSS_RGBCOLOR</dt> 
<dd>A string beginning with '#', with no escapes (such as '#fff' or '#c0ffee'), a colour name (like red) or an array ref with three to four elements:  <pre> [$r, $g, $b]
 [$r, $g, $b, $alpha]
    </pre> <p>The elements are either CSSValue objects or array refs of argument lists, as with &quot;CSS_RECT&quot;.</p> </dd>
</dl> <h2>CONSTANTS</h2>
<p>The following constants can be imported with &quot;use CSS::DOM::Value::Primitive ':all'&quot;. They represent the type of primitive value.</p>
<dl> 
<dt>CSS_UNKNOWN</dt> 
 
<dt>CSS_NUMBER</dt> 
 
<dt>CSS_PERCENTAGE</dt> 
 
<dt>CSS_EMS</dt> 
 
<dt>CSS_EXS</dt> 
 
<dt>CSS_PX</dt> 
 
<dt>CSS_CM</dt> 
 
<dt>CSS_MM</dt> 
 
<dt>CSS_IN</dt> 
 
<dt>CSS_PT</dt> 
 
<dt>CSS_PC</dt> 
 
<dt>CSS_DEG</dt> 
 
<dt>CSS_RAD</dt> 
 
<dt>CSS_GRAD</dt> 
 
<dt>CSS_MS</dt> 
 
<dt>CSS_S</dt> 
 
<dt>CSS_HZ</dt> 
 
<dt>CSS_KHZ</dt> 
 
<dt>CSS_DIMENSION</dt> 
 
<dt>CSS_STRING</dt> 
 
<dt>CSS_URI</dt> 
 
<dt>CSS_IDENT</dt> 
 
<dt>CSS_ATTR</dt> 
 
<dt>CSS_COUNTER</dt> 
 
<dt>CSS_RECT</dt> 
 
<dt>CSS_RGBCOLOR</dt> 

</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Value</p>
<p>CSS::DOM::Value::List</p>
<p>CSS::DOM::Style</p>
