---
title: "XML::LibXML::Text(3)"
name: "xml-libxml-text"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-text/"
description: "XML::LibXML::Text – XML::LibXML Class for Text Nodes"
---

<p>XML::LibXML::Text – XML::LibXML Class for Text Nodes</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  # Only methods specific to Text nodes are listed here,
  # see the XML::LibXML::Node manpage for other methods
  $text = XML::LibXML::Text-&gt;new( $content );
  $nodedata = $text-&gt;data;
  $text-&gt;setData( $text_content );
  $text-&gt;substringData($offset, $length);
  $text-&gt;appendData( $somedata );
  $text-&gt;insertData($offset, $string);
  $text-&gt;deleteData($offset, $length);
  $text-&gt;deleteDataString($remstring, $all);
  $text-&gt;replaceData($offset, $length, $string);
  $text-&gt;replaceDataString($old, $new, $flag);
  $text-&gt;replaceDataRegEx( $search_cond, $replace_cond, $reflags );</code></pre><h2>DESCRIPTION</h2>
<p>Unlike the DOM specification, XML::LibXML implements the text node as the base class of all character data node. Therefore there exists no CharacterData class. This allows one to apply methods of text nodes also to Comments and CDATA-sections.</p> <h2>METHODS</h2>
<p>The class inherits from XML::LibXML::Node. The documentation for Inherited methods is not listed here.</p>
<p>Many functions listed here are extensively documented in the DOM Level 3 specification (&lt;http://www.w3.org/TR/DOM-Level-3-Core/&gt;). Please refer to the specification for extensive documentation.</p>
<dl> 
<dt>new</dt> 
<dd> <pre>  $text = XML::LibXML::Text-&gt;new( $content );
    </pre> <p>The constructor of the class. It creates an unbound text node.</p> </dd> 
<dt>data</dt> 
<dd> <pre>  $nodedata = $text-&gt;data;
    </pre> <p>Although there exists the &quot;nodeValue&quot; attribute in the Node class, the DOM specification defines data as a separate attribute. &quot;XML::LibXML&quot; implements these two attributes not as different attributes, but as aliases, such as &quot;libxml2&quot; does. Therefore</p>  <pre>  $text-&gt;data;
    </pre> <p>and</p>  <pre>  $text-&gt;nodeValue;
    </pre> <p>will have the same result and are not different entities.</p> </dd> 
<dt>setData($string)</dt> 
<dd> <pre>  $text-&gt;setData( $text_content );
    </pre> <p>This function sets or replaces text content to a node. The node has to be of the type &quot;text&quot;, &quot;cdata&quot; or &quot;comment&quot;.</p> </dd> 
<dt>substringData($offset,$length)</dt> 
<dd> <pre>  $text-&gt;substringData($offset, $length);
    </pre> <p>Extracts a range of data from the node. (DOM Spec) This function takes the two parameters $offset and $length and returns the sub-string, if available.</p> <p>If the node contains no data or $offset refers to an non-existing string index, this function will return <i>undef</i>. If $length is out of range &quot;substringData&quot; will return the data starting at $offset instead of causing an error.</p> </dd> 
<dt>appendData($string)</dt> 
<dd> <pre>  $text-&gt;appendData( $somedata );
    </pre> <p>Appends a string to the end of the existing data. If the current text node contains no data, this function has the same effect as &quot;setData&quot;.</p> </dd> 
<dt>insertData($offset,$string)</dt> 
<dd> <pre>  $text-&gt;insertData($offset, $string);
    </pre> <p>Inserts the parameter $string at the given $offset of the existing data of the node. This operation will not remove existing data, but change the order of the existing data.</p> <p>The $offset has to be a positive value. If $offset is out of range, &quot;insertData&quot; will have the same behaviour as &quot;appendData&quot;.</p> </dd> 
<dt>deleteData($offset, $length)</dt> 
<dd> <pre>  $text-&gt;deleteData($offset, $length);
    </pre> <p>This method removes a chunk from the existing node data at the given offset. The $length parameter tells, how many characters should be removed from the string.</p> </dd> 
<dt>deleteDataString($string, [$all])</dt> 
<dd> <pre>  $text-&gt;deleteDataString($remstring, $all);
    </pre> <p>This method removes a chunk from the existing node data. Since the DOM spec is quite unhandy if you already know &quot;which&quot; string to remove from a text node, this method allows more perlish code :)</p> <p>The functions takes two parameters: <i>$string</i><i></i> and optional the <i></i><i>$all</i><i></i> flag. If $all is not set, <i>undef</i> or <i>0</i>, &quot;deleteDataString&quot; will remove only the first occurrence of $string. If $all is <i>TRUE</i>&quot;deleteDataString&quot; will remove all occurrences of <i></i><i>$string</i><i></i> from the node data.</p> </dd> 
<dt>replaceData($offset, $length, $string)</dt> 
<dd> <pre>  $text-&gt;replaceData($offset, $length, $string);
    </pre> <p>The DOM style version to replace node data.</p> </dd> 
<dt>replaceDataString($oldstring, $newstring, [$all])</dt> 
<dd> <pre>  $text-&gt;replaceDataString($old, $new, $flag);
    </pre> <p>The more programmer friendly version of <b>replaceData()</b> :)</p> <p>Instead of giving offsets and length one can specify the exact string (<i>$oldstring</i><i></i>) to be replaced. Additionally the <i></i><i>$all</i><i></i> flag allows one to replace all occurrences of <i></i><i>$oldstring</i><i></i>.</p> </dd> 
<dt>replaceDataRegEx( $search_cond, $replace_cond, $reflags )</dt> 
<dd> <pre>  $text-&gt;replaceDataRegEx( $search_cond, $replace_cond, $reflags );
    </pre> <p>This method replaces the node's data by a &quot;simple&quot; regular expression. Optional, this function allows one to pass some flags that will be added as flag to the replace statement.</p> <p><i>NOTE:</i> This is a shortcut for</p>  <pre>  my $datastr = $node-&gt;getData();
   $datastr =~ s/somecond/replacement/g; # 'g' is just an example for any flag
   $node-&gt;setData( $datastr );
    </pre> <p>This function can make things easier to read for simple replacements. For more complex variants it is recommended to use the code snippet above.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
