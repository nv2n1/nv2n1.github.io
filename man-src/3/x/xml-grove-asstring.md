---
title: "XML::Grove::AsString(3)"
name: "xml-grove-asstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grove-asstring/"
description: "XML::Grove::AsString – output content of XML objects as a string"
---

<p>XML::Grove::AsString – output content of XML objects as a string</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Grove::AsString;
 # Using as_string method on XML::Grove::Document or XML::Grove::Element:
 $string = $xml_object-&gt;as_string OPTIONS;
 $string = $element-&gt;attr_as_string $attr, OPTIONS;
 # Using an XML::Grove::AsString instance:
 $writer = new XML::Grove::AsString OPTIONS;
 $string = $writer-&gt;as_string($xml_object);
 $writer-&gt;as_string($xml_object, $file_handle);</code></pre><h2>DESCRIPTION</h2>
<p>Calling `&quot;as_string&quot;' on an XML object returns the character data contents of that object as a string, including all elements below that object. Calling `&quot;attr_as_string&quot;' on an element returns the contents of the named attribute as a string. Comments, processing instructions, and, by default, entities all return an empty string.</p>
<p><i>OPTIONS</i> may either be a key-value list or a hash containing the options described below. <i>OPTIONS</i> may be modified directly in the object. The default options are no filtering and entities are mapped to empty strings.</p> <h2>OPTIONS</h2>
<dl> 
<dt>Filter</dt> 
<dd>`&quot;Filter&quot;' is an anonymous sub that gets called to process character data before it is appended to the string to be returned. This can be used, for example, to escape characters that are special in output formats. The `&quot;Filter&quot;' sub is called like this:  <pre>    $string = &amp;$filter ($character_data);
    </pre> </dd> 
<dt>EntityMap</dt> 
<dd>`&quot;EntityMap&quot;' is an object that accepts `&quot;lookup&quot;' methods or an anonymous sub that gets called with the entity replacement text (data) and mapper options as arguments and returns the corresponding character replacements. It is called like this if it is an object:  <pre>    $replacement_text = $entity_map-&gt;lookup ($entity_data,
                                             $entity_map_options);
    </pre> <p>or this if it is a sub:</p>  <pre>    $replacement_text = &amp;$entity_map ($entity_data,
                                      $entity_map_options);
    </pre> </dd> 
<dt>EntityMapOptions</dt> 
<dd>`&quot;EntityMapOptions&quot;' is a hash passed through to the `&quot;lookup&quot;' method or anonymous sub, the type of value is defined by the entity mapping package or the anonymous sub.</dd> 
<dt>EntityMapFilter</dt> 
<dd>`&quot;EntityMapFilter&quot;' is a flag to indicate if mapped entities should be filtered after mapping.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here is an example of entity mapping using the Text::EntityMap module:</p>

<pre>    use Text::EntityMap;
    use XML::Grove::AsString;
    $html_iso_dia = Text::EntityMap-&gt;load ('ISOdia.2html');
    $html_iso_pub = Text::EntityMap-&gt;load ('ISOpub.2html');
    $html_map = Text::EntityMap-&gt;group ($html_iso_dia,
                                        $html_iso_pub);
    $element-&gt;as_string (EntityMap =&gt; $html_map);
</pre> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>XML::Grove</b>(3)</p>
<p>Extensible Markup Language (XML) &lt;http://www.w3c.org/XML&gt;</p>
