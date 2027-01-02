---
title: "CSS::DOM::Constants(3)"
name: "css-dom-constants"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-constants/"
description: "CSS::DOM::Constants – Constants for CSS::DOM"
---

<p>CSS::DOM::Constants – Constants for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM::Constants ':all';
  
  # or
  
  use CSS::DOM::Constants ':rule';
  
  # or individually
  
  use CSS::DOM::Constants 'SYNTAX_ERR', ...;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides all the constants used by CSS::DOM.</p> <h2>EXPORTS</h2>
<p>You can import individual constants by name, or all of them with the ':all' tag. In addition, you can specify one of the following tags, to import a group of constants (which can also be imported from other CSS::DOM modules):</p>
<dl> 
<dt>:exception</dt> 
<dd>All the constants listed under &quot;EXPORTS&quot; in CSS::DOM::Exception.</dd> 
<dt>:rule</dt> 
<dd>All the constants listed under &quot;EXPORTS&quot; in CSS::DOM::Rule.</dd> 
<dt>:value</dt> 
<dd>All the constants listed under &quot;CONSTANTS&quot; in CSS::DOM::Value.</dd> 
<dt>:primitive</dt> 
<dd>All the constants listed under &quot;CONSTANTS&quot; in CSS::DOM::Value::Primitive.</dd>
</dl>
<p>There is also a %SuffixToConst hash which maps dimension suffixes (such as 'px'; all lowercase) to CSSPrimitiveValue type constants (such as &quot;CSS_PX&quot;). This is included in the ':all' tag.</p> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Exception</p>
<p>CSS::DOM::Rule</p>
