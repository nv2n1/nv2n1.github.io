---
title: "JE::LValue(3)"
name: "je-lvalue"
section: "3"
letter: "j"
url: "/docs/linux/man/3-je-lvalue/"
description: "JE::LValue – JavaScript lvalue class"
---

<p>JE::LValue – JavaScript lvalue class</p> <h2>SYNOPSIS</h2>
<pre><code>  use JE::LValue;
  $lv = new JE::LValue $some_obj, 'property_name';
  $lv-&gt;get;         # get property
  $lv-&gt;set($value)  # set property
  $lv-&gt;some_other_method  # same as $lv-&gt;get-&gt;some_other_method</code></pre><h2>DESCRIPTION</h2>
<p>This class implements JavaScript lvalues (called &quot;Reference Types&quot; by the ECMAScript specification).</p> <h2>METHODS AND OVERLOADING</h2>
<p>If a method is called that is not listed here, it will be passed to the property referenced by the lvalue. (See the last item in the SYNOPSIS, above.) For this reason, you should never call &quot;UNIVERSAL::can&quot; on a JE::LValue, but, rather, call it as a method (&quot;$lv-&gt;can(...)&quot;), unless you really know what you are doing.</p>
<p>Similarly, if you try to use an overloaded operator, it will be passed on to the object that the lvalue references, such that &quot;!$lvalue&quot; is the same as calling &quot;!$lvalue-&gt;get&quot;.</p>
<dl> 
<dt>$lv = new JE::LValue $obj, $property</dt> 
<dd>Creates an lvalue/reference with $obj as the base object and $property as the property name. If $obj is undefined or null, a TypeError is thrown. To create a lvalue that has no base object, and which will throw a ReferenceError when &quot;-&gt;get&quot; is called and create a global property upon invocation of &quot;-&gt;set&quot;, pass an unblessed reference to a global object as the first argument. (This is used by bare identifiers in JS expressions.)</dd> 
<dt>$lv-&gt;get</dt> 
<dd>Gets the value of the property.</dd> 
<dt>$lv-&gt;set($value)</dt> 
<dd>Sets the property to $value and returns $value. If the lvalue has no base object, the global object will become its base object automatically. &lt;Note:&gt; Whether the lvalue object itself is modified in the latter case is not set in stone yet. (Currently it is modified, but that may change.)</dd> 
<dt>$lv-&gt;call(@args)</dt> 
<dd>If the property is a function, this calls the function with the base object as the 'this' value.</dd> 
<dt>$lv-&gt;base</dt> 
<dd>Returns the base object. If there isn't any, it returns undef or an empty list, depending on context.</dd> 
<dt>$lv-&gt;property</dt> 
<dd>Returns the property name.</dd>
</dl>
