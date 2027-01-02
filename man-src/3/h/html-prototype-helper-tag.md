---
title: "HTML::Prototype::Helper::Tag(3)"
name: "html-prototype-helper-tag"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-prototype-helper-tag/"
description: "HTML::Prototype::Helper::Tag – Defines a tag object needed by HTML::Prototype"
---

<p>HTML::Prototype::Helper::Tag – Defines a tag object needed by HTML::Prototype</p> <h2>SYNOPSIS</h2>
<pre><code>        use HTML::Prototype::Helper;</code></pre><h2>DESCRIPTION</h2>
<p>Defines a tag object needed by HTML::Prototype</p> <h3>REMARKS</h3>
<p>Until version 1.43, the internal function <i></i><i>$self</i><i>-</i>_tag&gt; used <i></i><i>$tag</i><i>-</i>as_XML&gt; as its return value. By now, it will use <i></i><i>$tag</i><i>-</i>as_HTML( $entities )&gt; to invokee <i>HTML::Entities::encode_entities</i>. This behaviour can be overridden by setting <i></i><i>$HTML::Prototype::Helper::Tag::USE_ASXML_FOR_TAG</i><i></i> to 1.</p> <h3>METHODS</h3>
<dl> 
<dt>HTML::Prototype::Helper::Tag-&gt;new( $object_name, $method_name, $template_object, $local_binding, $object )</dt> 
 
<dt>$tag-&gt;object_name( [$object_name] )</dt> 
 
<dt>$tag-&gt;method_name( [$method_name] )</dt> 
 
<dt>$tag-&gt;template_object( [$template_object] )</dt> 
 
<dt>$tag-&gt;local_binding( [$local_binding] )</dt> 
 
<dt>$tag-&gt;object( [$object] )</dt> 
 
<dt>$tag-&gt;value( )</dt> 
 
<dt>$tag-&gt;value_before_type_cast( )</dt> 
 
<dt>$tag-&gt;to_input_field_tag( $field_type, \%options )</dt> 
 
<dt>$tag-&gt;to_content_tag( $tag_name, $value, \%options )</dt> 

</dl> <h2>SEE ALSO</h2>
<p>HTML::Prototype, &lt;http://prototype.conio.net/&gt;</p> <h2>AUTHOR</h2>
<p>Sascha Kiefer, &quot;esskar@cpan.org&quot;</p>
<p>Built around Prototype by Sam Stephenson. Much code is ported from Ruby on Rails javascript helpers.</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as perl itself.</p>
