---
title: "HTML::ElementSuper(3)"
name: "html-elementsuper"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-elementsuper/"
description: "HTML::ElementSuper – Perl extension for HTML::Element(3)"
---

<p>HTML::ElementSuper – Perl extension for HTML::Element(3)</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::ElementSuper;
  ### Positional extension
  $e = new HTML::ElementSuper 'font';
  $sibling_number = $e-&gt;addr();
  $e2 = new HTML::ElementSuper 'p';
  $e2-&gt;push_content($e);
  # 
  @coords = $e-&gt;position();
  $depth_in_pos_tree = $e-&gt;depth();
  ### Replacer extension
  $er = new HTML::ElementSuper 'font';
  # Tree beneath $er, if present, is dropped.
  $er-&gt;replace_content(new HTML::Element 'p');
  ### Wrapper extension
  $ew = new HTML::ElementSuper;
  $ew-&gt;push_content("Tickle me, baby");
  $ew-&gt;wrap_content(new HTML::Element 'font', color =&gt; 'pink');
  print $ew-&gt;as_HTML();
  ### Maskable extension
  $em = new HTML::ElementSuper 'td';
  $em-&gt;mask(1);
  print $em-&gt;as_HTML; # nada
  $em-&gt;mask(0);
  print $em-&gt;as_HTML; # $e and its children are visible
  ### Cloning of own tree or another element's tree
  ### (is this the correct clomenature?  :-)
  $a = new HTML::ElementSuper 'font', size =&gt; 2;
  $b = new HTML::ElementSuper 'font', color =&gt; 'red';
  $a_clone  = $a-&gt;clone;
  $b_clone = $a-&gt;clone($b);
  # Multiple elements can be cloned
  @clone_clones = $a_clone-&gt;clone($a_clone, $b_clone);</code></pre><h2>DESCRIPTION</h2>
<p>HTML::ElementSuper is an extension for <b>HTML::Element</b>(3) that provides several new methods to assist in element manipulation. An HTML::ElementSuper has the following additional properties:</p>

<pre>   * report is coordinate position in a tree of its peers
   * replace its contents
   * wrap its contents in a new element
   * mask itself so that it and its descendants are invisible to
     traverse()
   * clone itself and other HTML::Element based object trees
   * handle multiple values for attributes
</pre>
<p>Note that these extensions were originally developed to assist in implementing the <b>HTML::ElementTable</b>(3) class, but were thought to be of general enough utility to warrant their own package.</p> <h2>METHODS</h2>
<dl> 
<dt>new('tag', attr =&gt; 'value', ...)</dt> 
<dd>Return a new HTML::ElementSuper object. Exactly like the constructor for <b>HTML::Element</b>(3), takes a tag type and optional attributes.</dd> 
<dt>push_attr(attr =&gt; @values)</dt> 
<dd>Extend the value string for a particular attribute. An example of this might be when you'd like to assign multiple CSS classes to a single element. The attribute value is extended using white space as a separator.</dd> 
<dt><b>addr()</b></dt> 
<dd>Returns the position of this element in relation to its siblings based on the content of the parent, starting with 0. Returns undef if this element has no parent. In other words, this returns the index of this element in the content array of the parent.</dd> 
<dt><b>position()</b></dt> 
<dd>Returns the coordinates of this element in the tree it inhabits. This is accomplished by succesively calling <b>addr()</b> on ancestor elements until either a) an element that does not support these methods is found, or b) there are no more parents. The resulting list is the n-dimensional coordinates of the element in the tree.</dd> 
<dt>replace_content(@new_content)</dt> 
<dd>Simple shortcut method that deletes the current contents of the element before adding the new.</dd> 
<dt>wrap_content($wrapper_element)</dt> 
<dd>Wraps the existing content in the provided element. If the provided element happens to be a non-element, a push_content is performed instead.</dd> 
<dt>mask</dt> 
 
<dt>mask(mode)</dt> 
<dd>Toggles whether or not this element is visible to parental methods that visit the element tree using <b>traverse()</b>, such as <b>as_HTML()</b>. Valid arguments for <b>mask()</b> are 0 and 1. Returns the current setting without an argument. <p>This might seem like a strange method to have, but it helps in managing dynamic tree structures. For example, in <b>HTML::ElementTable</b>(3), when you expand a table cell you simply mask what it covers rather than destroy it. Shrinking the table cell reveals that content to <b>as_HTML()</b> once again.</p> </dd> 
<dt>clone</dt> 
 
<dt>clone(@elements)</dt> 
<dd>Returns a clone of elements and all of their descendants. Without arguments, the element clones itself, otherwise it clones the elements provided as arguments. Any element can be cloned as long as it is <b>HTML::Element</b>(3) based. This method is very handy for duplicating tree structures since an HTML::Element cannot have more than one parent at any given time...hence &quot;tree&quot;.</dd>
</dl> <h2>REQUIRES</h2>
<p><b>HTML::Element</b>(3), <b>Data::Dumper</b>(3)</p> <h2>AUTHOR</h2>
<p>Matthew P. Sisk, &lt;<i>sisk@mojotoad.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2010 Matthew P. Sisk. All rights reserved. All wrongs revenged. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>HTML::Element</b>(3), <b>HTML::ElementGlob</b>(3), <b>HTML::ElementRaw</b>(3), <b>HTML::ElementTable</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
