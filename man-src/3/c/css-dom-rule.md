---
title: "CSS::DOM::Rule(3)"
name: "css-dom-rule"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-rule/"
description: "CSS::DOM::Rule – CSS rule class for CSS::DOM"
---

<p>CSS::DOM::Rule – CSS rule class for CSS::DOM</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM::Rule ':all'; # import constants
  use CSS::DOM;
  $sheet = new CSS::DOM;
  $sheet-&gt;insertRule('bla blah blah {}');
  $rule = $sheet-&gt;cssRules-&gt;[0];
  
  $rule-&gt;type; # STYLE_RULE
  $rule-&gt;cssText; # 'bla blah blah {}' or similar
  $rule-&gt;cssText('p { margin: 0 }'); # replace it
  $rule-&gt;parentStyleSheet; # $sheet</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the CSS rule class for CSS::DOM. It implements the CSSRule and CSSUnknownRule DOM interfaces.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<p>Only call the constructor on this class to create an 'unknown' rule. You have to call the constructor on a particular subclass to get another type. Normally you do not need to call this directly anyway. (See CSS::DOM's &quot;parse&quot; and &quot;insertRule&quot; methods.) But just in case you do want to call it, here it is:</p>

<pre>  new CSS::DOM::Rule $parent; # unknown rule
  
  require CSS::DOM::Rule::Style
  new CSS::DOM::Rule::Style $parent;
  # etc.
</pre>
<p>$parent is the parent rule, if the rule is nested, or the parent style sheet otherwise.</p> <h3>Object Methods</h3>
<dl> 
<dt>type</dt> 
<dd>Returns one of the constants below indicating the type of rule.</dd> 
<dt>cssText</dt> 
<dd>Returns this rule's CSS code. If you pass an argument, it will be parsed as the new CSS code for this rule (replacing the existing data), and the old value will be returned. This method will die if the replacement CSS code creates a different type of rule.</dd> 
<dt>parentStyleSheet</dt> 
<dd>This returns the style sheet to which the rule belongs.</dd> 
<dt>parentRule</dt> 
<dd>This returns the rule's parent rule, if there is one, or an empty list otherwise. There is only a parent rule if this one is nested, e.g., inside a media rule.</dd>
</dl> <h2>EXPORTS</h2>
<p>The following constants that indicate the type of rule will be exported on request (individually or with the ':all' tag):</p>

<pre>  UNKNOWN_RULE
  STYLE_RULE    
  CHARSET_RULE  
  IMPORT_RULE   
  MEDIA_RULE    
  FONT_FACE_RULE
  PAGE_RULE
</pre> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
<p>CSS::DOM::Rule::Style</p>
<p>CSS::DOM::Rule::Media</p>
<p>CSS::DOM::Rule::Page</p>
<p>CSS::DOM::Rule::Import</p>
