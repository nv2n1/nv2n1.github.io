---
title: "XML::Smart::DTD(3)"
name: "xml-smart-dtd"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-smart-dtd/"
description: "XML::Smart::DTD – DTD parser for XML::Smart."
---

<p>XML::Smart::DTD – DTD parser for XML::Smart.</p> <h2>DESCRIPTION</h2>
<p>This will parse DTD and provides methods to access the information stored in the DTD.</p> <h2>USAGE</h2>
<pre>  use XML::Smart::DTD ;
  my $dtd = XML::Smart::DTD-&gt;new('some.dtd') ;
  
  if ( $dtd-&gt;child_exists('tag1','subtag1') ) {
  ...
  }
  use Data::Dumper ;
  print Dumper( $dtd-&gt;tree ) ;
</pre>  <h2>METHODS</h2> <h3>attr_exists ( TAG , ATTR )</h3>
<p>Return <i>TRUE</i> if the attribute exists in the element TAG.</p> <h3>child_exists ( TAG , CHILD )</h3>
<p>Return <i>TRUE</i> if the child exists in the element TAG.</p> <h3>elem_exists ( TAG )</h3>
<p>Return <i>TRUE</i> if the element TAG exists.</p> <h3>error</h3>
<p>Return the error list.</p> <h3>get_attr_def ( TAG , ATTR )</h3>
<p>Return the default value of an attribute</p> <h3>get_attr_type ( TAG , ATTR )</h3>
<p>Return the attribute type.</p> <h3>get_attr_values ( TAG , ATTR )</h3>
<p>Return the defined values of an attribute.</p> <h3>get_attrs ( TAG )</h3>
<p>Return the attribute list of a element.</p> <h3>get_attrs_req ( TAG )</h3>
<p>Return the required attribute list of a element.</p> <h3>get_childs ( TAG )</h3>
<p>Return the child list of an element.</p> <h3>get_childs_req ( TAG )</h3>
<p>Return the required child list of an element.</p> <h3>get_elem_opt ( TAG )</h3>
<p>Return the occurrence option of an element:</p>

<pre>  !  REQUIRED AND ONLY ONE MATCH
  +  1 or more
  *  0 or more
  ?  0 or 1
</pre> <h3>get_elem_child_opt ( TAG , CHILD )</h3>
<p>Same of <i></i><b><i>get_elem_opt()</i></b><i></i> but this element as a child of an element.</p> <h3>is_attr_fix ( TAG , ATTR )</h3>
<p>Return <i>TRUE</i> if an attribute is <i>FIXED</i>.</p> <h3>is_attr_req ( TAG , ATTR )</h3>
<p>Return <i>TRUE</i> if an attribute is <i>REQUIRED</i>.</p> <h3>is_elem_any ( TAG )</h3>
<p>Return <i>TRUE</i> if an element is <i>ANY</i>.</p> <h3>is_elem_child_multi ( TAG , CHILD )</h3>
<p>Return <i>TRUE</i> if an element can have multiple occurrences as a child of TAG.</p> <h3>is_elem_child_opt ( TAG , CHILD )</h3>
<p>Return <i>TRUE</i> if an element is optional as a child of TAG.</p> <h3>is_elem_child_req ( TAG , CHILD )</h3>
<p>Return <i>TRUE</i> if an element is optional as a child of TAG.</p> <h3>is_elem_child_uniq ( TAG , CHILD )</h3>
<p>Return <i>TRUE</i> if an element is required and unique as a child of TAG.</p> <h3>is_elem_pcdata ( TAG )</h3>
<p>Return <i>TRUE</i> if an element is <i>PCDATA</i> (have content).</p> <h3>is_elem_empty ( TAG )</h3>
<p>Return <i>TRUE</i> if an element is <i>EMPTY</i> (doesn't have attributes, content or children).</p> <h3>is_elem_multi ( TAG )</h3>
<p>Return <i>TRUE</i> if an element can have multiple occurrences globally.</p> <h3>is_elem_opt ( TAG )</h3>
<p>Return <i>TRUE</i> if an element is optional globally.</p> <h3>is_elem_parent ( TAG , @PARENTS )</h3>
<p>Return <i>TRUE</i> if the list of @PARENTS can be parent of element TAG.</p> <h3>is_elem_req</h3>
<p>Return <i>TRUE</i> if an element is required globally.</p> <h3>is_elem_uniq</h3>
<p>Return <i>TRUE</i> if an element is unique and required globally.</p> <h3>root</h3>
<p>Return the root name of the DTD.</p> <h3>tree</h3>
<p>Return the HASH tree of the DTD.</p> <h2>SEE ALSO</h2>
<p>XML::Smart, XML::DTDParser.</p> <h2>AUTHOR</h2>
<p>Graciliano M. P. &lt;gm@virtuasites.com.br&gt;</p>
<p>I will appreciate any type of feedback (include your opinions and/or suggestions). ;-P</p> <h2>THANKS</h2>
<p>Thanks to Jenda@Krynicky.cz http://Jenda.Krynicky.cz that is the author of XML::DTDParser.</p> <h2>COPYRIGHT</h2>
<p>The DTD parser was based on XML-DTDParser-1.7 by Jenda@Krynicky.cz http://Jenda.Krynicky.cz</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
