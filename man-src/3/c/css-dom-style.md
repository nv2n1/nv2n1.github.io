---
title: "CSS::DOM::Style(3)"
name: "css-dom-style"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-style/"
description: "CSS::DOM::Style – CSS style declaration class for CSS::DOM"
---

<p>CSS::DOM::Style – CSS style declaration class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM::Style;
  
  $style = CSS::DOM::Style::parse(' text-decoration: none ');
  
  $style-&gt;cssText; # returns 'text-decoration: none'
  $style-&gt;cssText('color: blue'); # replace contents
  
  $style-&gt;getPropertyValue('color'); # 'blue'
  $style-&gt;color;                     # same
  $style-&gt;setProperty(color=&gt;'green'); # change it
  $style-&gt;color('green');              # same</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the CSS style declaration class for CSS::DOM. (A style declaration is what comes between the braces in &quot;p { margin: 0 }&quot;.) It implements the CSSStyleDeclaration DOM interface.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>CSS::DOM::Style::parse( $string )</dt> 
 
<dt>CSS::DOM::Style::parse( $string, property_parser =&gt; $parser )</dt> 
<dd>This parses the $string and returns a new style declaration object. This is useful if you have text from an HTML &quot;style&quot; attribute, for instance. <p>For details on $property_parser, see CSS::DOM::PropertyParser.</p> </dd> 
<dt>new CSS::DOM::Style $owner_rule</dt> 
 
<dt>new CSS::DOM::Style owner =&gt; $owner_rule, property_parser =&gt; $p</dt> 
<dd>You don't normally need to call this, but, in case you do, here it is. $owner_rule, which is optional, is expected to be a CSS::DOM::Rule object, or a subclass like CSS::DOM::Rule::Style.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>cssText ( $new_value )</dt> 
<dd>Returns the body of this style declaration (without the braces). If you pass an argument, it will parsed and replace the existing CSS data.</dd> 
<dt>getPropertyValue ( $name )</dt> 
<dd>Returns the value of the named CSS property as a string.</dd> 
<dt>getPropertyCSSValue ( $name )</dt> 
<dd>Returns an object representing the property's value. (See CSS::DOM::Value.)</dd> 
<dt>removeProperty ( $name )</dt> 
<dd>Removes the named property, returning its value.</dd> 
<dt>getPropertyPriority</dt> 
<dd>Returns the property's priority. This is usually the empty string or the word 'important'.</dd> 
<dt>setProperty ( $name, $value, $priority )</dt> 
<dd>Sets the CSS property named $name, giving it a value of $value and setting the priority to $priority.</dd> 
<dt>length</dt> 
<dd>Returns the number of properties</dd> 
<dt>item ( $index )</dt> 
<dd>Returns the name of the property at the given index.</dd> 
<dt>parentRule</dt> 
<dd>Returns the rule to which this declaration belongs.</dd> 
<dt>modification_handler ( $coderef )</dt> 
<dd>This method, not part of the DOM, allows you to attach a call-back routine that is run whenever a change occurs to the style object (with the style object as its only argument). If you call it without an argument it returns the current handler. With an argument, it returns the old value after setting it.</dd> 
<dt>property_parser</dt> 
<dd>This returns the parser that was passed to the constructor.</dd>
</dl>
<p>This module also has methods for accessing each CSS property directly. Simply capitalise each letter in a CSS property name that follows a hyphen, then remove the hyphens, and you'll have the method name. E.g., call the &quot;borderBottomWidth&quot; method to get/set the border-bottom-width property. One exception to this is that &quot;cssFloat&quot; is the method used to access the 'float' property. (But you can also use the &quot;float&quot; method, though it's not part of the DOM standard.)</p> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Rule::Style</p>
<p>CSS::DOM::PropertyParser</p>
<p>HTML::DOM::Element</p>
