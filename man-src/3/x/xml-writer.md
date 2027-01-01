---
title: "XML::Writer(3)"
name: "xml-writer"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-writer/"
description: "XML::Writer – Perl extension for writing XML documents."
---

<p>XML::Writer – Perl extension for writing XML documents.</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::Writer;
  use IO::File;
  my $output = IO::File-&gt;new("&gt;output.xml");
  my $writer = XML::Writer-&gt;new(OUTPUT =&gt; $output);
  $writer-&gt;startTag("greeting",
                    "class" =&gt; "simple");
  $writer-&gt;characters("Hello, world!");
  $writer-&gt;endTag("greeting");
  $writer-&gt;end();
  $output-&gt;close();</code></pre><h2>DESCRIPTION</h2>
<p>XML::Writer is a helper module for Perl programs that write an XML document. The module handles all escaping for attribute values and character data and constructs different types of markup, such as tags, comments, and processing instructions.</p>
<p>By default, the module performs several well-formedness checks to catch errors during output. This behaviour can be extremely useful during development and debugging, but it can be turned off for production-grade code.</p>
<p>The module can operate either in regular mode in or Namespace processing mode. In Namespace mode, the module will generate Namespace Declarations itself, and will perform additional checks on the output.</p>
<p>Additional support is available for a simplified data mode with no mixed content: newlines are automatically inserted around elements and elements can optionally be indented based as their nesting level.</p> <h2>METHODS</h2> <h3>Writing XML</h3>
<dl> 
<dt>new([$params])</dt> 
<dd>Create a new XML::Writer object:  <pre>  my $writer = XML::Writer-&gt;new(OUTPUT =&gt; $output, NEWLINES =&gt; 1);
    </pre> <p>Arguments are an anonymous hash array of parameters:</p> </dd>
</dl> <dl> 
<dt>OUTPUT</dt> 
<dd>An object blessed into IO::Handle or one of its subclasses (such as IO::File), or a reference to a string, or any blessed object that has a <b>print()</b> method; if this parameter is not present, the module will write to standard output. If a string reference is passed, it will capture the generated XML (as a string; to get bytes use the &quot;Encode&quot; module). <p>If the string <i>self</i> is passed, the output will be captured internally by the object, and can be accessed via the &quot;to_string()&quot; method, or by calling the object in a string context.</p>  <pre>    my $writer = XML::Writer-&gt;new( OUTPUT =&gt; 'self' );
    $writer-&gt;dataElement( hello =&gt; 'world' );
    print $writer-&gt;to_string;  # outputs &lt;hello&gt;world&lt;/hello&gt;
    print &quot;$writer&quot;;           # ditto
    </pre> </dd> 
<dt>NAMESPACES</dt> 
<dd>A true (1) or false (0, undef) value; if this parameter is present and its value is true, then the module will accept two-member array reference in the place of element and attribute names, as in the following example:  <pre>  my $rdfns = &quot;http://www.w3.org/1999/02/22-rdf-syntax-ns#&quot;;
  my $writer = XML::Writer-&gt;new(NAMESPACES =&gt; 1);
  $writer-&gt;startTag([$rdfns, &quot;Description&quot;]);
    </pre> <p>The first member of the array is a namespace URI, and the second part is the local part of a qualified name. The module will automatically generate appropriate namespace declarations and will replace the URI part with a prefix.</p> </dd> 
<dt>PREFIX_MAP</dt> 
<dd>A hash reference; if this parameter is present and the module is performing namespace processing (see the NAMESPACES parameter), then the module will use this hash to look up preferred prefixes for namespace URIs:  <pre>  my $rdfns = &quot;http://www.w3.org/1999/02/22-rdf-syntax-ns#&quot;;
  my $writer = XML::Writer-&gt;new(NAMESPACES =&gt; 1,
                               PREFIX_MAP =&gt; {$rdfns =&gt; 'rdf'});
    </pre> <p>The keys in the hash table are namespace URIs, and the values are the associated prefixes. If there is not a preferred prefix for the namespace URI in this hash, then the module will automatically generate prefixes of the form &quot;__NS1&quot;, &quot;__NS2&quot;, etc.</p> <p>To set the default namespace, use '' for the prefix.</p> </dd> 
<dt>FORCED_NS_DECLS</dt> 
<dd>An array reference; if this parameter is present, the document element will contain declarations for all the given namespace URIs. Declaring namespaces in advance is particularly useful when a large number of elements from a namespace are siblings, but don't share a direct ancestor from the same namespace.</dd> 
<dt>NEWLINES</dt> 
<dd>A true or false value; if this parameter is present and its value is true, then the module will insert an extra newline before the closing delimiter of start, end, and empty tags to guarantee that the document does not end up as a single, long line. If the parameter is not present, the module will not insert the newlines.</dd> 
<dt>UNSAFE</dt> 
<dd>A true or false value; if this parameter is present and its value is true, then the module will skip most well-formedness error checking. If the parameter is not present, the module will perform the well-formedness error checking by default. Turn off error checking at your own risk!</dd> 
<dt>DATA_MODE</dt> 
<dd>A true or false value; if this parameter is present and its value is true, then the module will enter a special data mode, inserting newlines automatically around elements and (unless UNSAFE is also specified) reporting an error if any element has both characters and elements as content.</dd> 
<dt>DATA_INDENT</dt> 
<dd>A numeric value or white space; if this parameter is present, it represents the indent step for elements in data mode (it will be ignored when not in data mode). If it is white space it will be repeated for each level of indentation.</dd> 
<dt>ENCODING</dt> 
<dd>A character encoding to use for the output; currently this must be one of 'utf-8' or 'us-ascii'. If present, it will be used for the underlying character encoding and as the default in the XML declaration. All character data should be passed as Unicode strings when an encoding is set.</dd> 
<dt>CHECK_PRINT</dt> 
<dd>A true or false value; if this parameter is present and its value is true, all prints to the underlying output will be checked for success. Failures will cause a croak rather than being ignored.</dd>
</dl> 
<dl> 
<dt><b>end()</b></dt> 
<dd>Finish creating an XML document. This method will check that the document has exactly one document element, and that all start tags are closed:  <pre>  $writer-&gt;end();
    </pre> <p>If <i>OUTPUT</i> as been set to <i>self</i>, &quot;end()&quot; will return the generated document as well.</p> </dd> 
<dt>xmlDecl([$encoding, $standalone])</dt> 
<dd>Add an XML declaration to the beginning of an XML document. The version will always be &quot;1.0&quot;. If you provide a non-null encoding or standalone argument, its value will appear in the declaration (any non-null value for standalone except 'no' will automatically be converted to 'yes'). If not given here, the encoding will be taken from the ENCODING argument. Pass the empty string to suppress this behaviour.  <pre>  $writer-&gt;xmlDecl(&quot;UTF-8&quot;);
    </pre> </dd> 
<dt>doctype($name, [$publicId, $systemId])</dt> 
<dd>Add a DOCTYPE declaration to an XML document. The declaration must appear before the beginning of the root element. If you provide a publicId, you must provide a systemId as well, but you may provide just a system ID by passing 'undef' for the publicId.  <pre>  $writer-&gt;doctype(&quot;html&quot;);
    </pre> </dd> 
<dt>comment($text)</dt> 
<dd>Add a comment to an XML document. If the comment appears outside the document element (either before the first start tag or after the last end tag), the module will add a carriage return after it to improve readability. In data mode, comments will be treated as empty tags:  <pre>  $writer-&gt;comment(&quot;This is a comment&quot;);
    </pre> </dd> 
<dt>pi($target [, $data])</dt> 
<dd>Add a processing instruction to an XML document:  <pre>  $writer-&gt;pi('xml-stylesheet', 'href=&quot;style.css&quot; type=&quot;text/css&quot;');
    </pre> <p>If the processing instruction appears outside the document element (either before the first start tag or after the last end tag), the module will add a carriage return after it to improve readability.</p> <p>The $target argument must be a single XML name. If you provide the $data argument, the module will insert its contents following the $target argument, separated by a single space.</p> </dd> 
<dt>startTag($name [, $aname1 =&gt; $value1, ...])</dt> 
<dd>Add a start tag to an XML document. Any arguments after the element name are assumed to be name/value pairs for attributes: the module will escape all '&amp;', '&lt;', '&gt;', and '&quot;' characters in the attribute values using the predefined XML entities:  <pre>  $writer-&gt;startTag('doc', 'version' =&gt; '1.0',
                           'status' =&gt; 'draft',
                           'topic' =&gt; 'AT&amp;T');
    </pre> <p>All start tags must eventually have matching end tags.</p> </dd> 
<dt>emptyTag($name [, $aname1 =&gt; $value1, ...])</dt> 
<dd>Add an empty tag to an XML document. Any arguments after the element name are assumed to be name/value pairs for attributes (see <b>startTag()</b> for details):  <pre>  $writer-&gt;emptyTag('img', 'src' =&gt; 'portrait.jpg',
                           'alt' =&gt; 'Portrait of Emma.');
    </pre> </dd> 
<dt>endTag([$name])</dt> 
<dd>Add an end tag to an XML document. The end tag must match the closest open start tag, and there must be a matching and properly-nested end tag for every start tag:  <pre>  $writer-&gt;endTag('doc');
    </pre> <p>If the $name argument is omitted, then the module will automatically supply the name of the currently open element:</p>  <pre>  $writer-&gt;startTag('p');
  $writer-&gt;endTag();
    </pre> </dd> 
<dt>dataElement($name, $data [, $aname1 =&gt; $value1, ...])</dt> 
<dd>Print an entire element containing only character data. This is equivalent to  <pre>  $writer-&gt;startTag($name [, $aname1 =&gt; $value1, ...]);
  $writer-&gt;characters($data);
  $writer-&gt;endTag($name);
    </pre> </dd> 
<dt>characters($data)</dt> 
<dd>Add character data to an XML document. All '&lt;', '&gt;', and '&amp;' characters in the $data argument will automatically be escaped using the predefined XML entities:  <pre>  $writer-&gt;characters(&quot;Here is the formula: &quot;);
  $writer-&gt;characters(&quot;a &lt; 100 &amp;&amp; a &gt; 5&quot;);
    </pre> <p>You may invoke this method only within the document element (i.e. after the first start tag and before the last end tag).</p> <p>In data mode, you must not use this method to add whitespace between elements.</p> </dd> 
<dt>raw($data)</dt> 
<dd>Print data completely unquoted and unchecked to the XML document. For example &quot;raw('&lt;')&quot; will print a literal &lt; character. This necessarily bypasses all well-formedness checking, and is therefore only available in unsafe mode. <p>This can sometimes be useful for printing entities which are defined for your XML format but the module doesn't know about, for example &amp;nbsp; for XHTML.</p> </dd> 
<dt>cdata($data)</dt> 
<dd>As &quot;characters()&quot; but writes the data quoted in a CDATA section, that is, between &lt;![CDATA[ and ]]&gt;. If the data to be written itself contains ]]&gt;, it will be written as several consecutive CDATA sections.</dd> 
<dt>cdataElement($name, $data [, $aname1 =&gt; $value1, ...])</dt> 
<dd>As &quot;dataElement()&quot; but the element content is written as one or more CDATA sections (see &quot;cdata()&quot;).</dd> 
<dt>setOutput($output)</dt> 
<dd>Set the current output destination, as in the OUTPUT parameter for the constructor.</dd> 
<dt><b>getOutput()</b></dt> 
<dd>Return the current output destination, as in the OUTPUT parameter for the constructor.</dd> 
<dt>setDataMode($mode)</dt> 
<dd>Enable or disable data mode, as in the DATA_MODE parameter for the constructor.</dd> 
<dt><b>getDataMode()</b></dt> 
<dd>Return the current data mode, as in the DATA_MODE parameter for the constructor.</dd> 
<dt>setDataIndent($step)</dt> 
<dd>Set the indent step for data mode, as in the DATA_INDENT parameter for the constructor.</dd> 
<dt><b>getDataIndent()</b></dt> 
<dd>Return the indent step for data mode, as in the DATA_INDENT parameter for the constructor.</dd>
</dl> <h3>Querying XML</h3>
<dl> 
<dt>in_element($name)</dt> 
<dd>Return a true value if the most recent open element matches $name:  <pre>  if ($writer-&gt;in_element('dl')) {
    $writer-&gt;startTag('dt');
  } else {
    $writer-&gt;startTag('li');
  }
    </pre> </dd> 
<dt>within_element($name)</dt> 
<dd>Return a true value if any open element matches $name:  <pre>  if ($writer-&gt;within_element('body')) {
    $writer-&gt;startTag('h1');
  } else {
    $writer-&gt;startTag('title');
  }
    </pre> </dd> 
<dt><b>current_element()</b></dt> 
<dd>Return the name of the currently open element:  <pre>  my $name = $writer-&gt;current_element();
    </pre> <p>This is the equivalent of</p>  <pre>  my $name = $writer-&gt;ancestor(0);
    </pre> </dd> 
<dt>ancestor($n)</dt> 
<dd>Return the name of the nth ancestor, where $n=0 for the current open element.</dd>
</dl> <h3>Additional Namespace Support</h3>
<p>As of 0.510, these methods may be used while writing a document.</p>
<dl> 
<dt>addPrefix($uri, $prefix)</dt> 
<dd>Add a preferred mapping between a Namespace URI and a prefix. See also the PREFIX_MAP constructor parameter. <p>To set the default namespace, omit the $prefix parameter or set it to ''.</p> </dd> 
<dt>removePrefix($uri)</dt> 
<dd>Remove a preferred mapping between a Namespace URI and a prefix.</dd> 
<dt>forceNSDecl($uri)</dt> 
<dd>Indicate that a namespace declaration for this URI should be included with the next element to be started.</dd>
</dl> <h2>ERROR REPORTING</h2>
<p>With the default settings, the XML::Writer module can detect several basic XML well-formedness errors:</p>
<ul> <li>Lack of a (top-level) document element, or multiple document elements.</li> <li>Unclosed start tags.</li> <li>Misplaced delimiters in the contents of processing instructions or comments.</li> <li>Misplaced or duplicate XML declaration(s).</li> <li>Misplaced or duplicate DOCTYPE declaration(s).</li> <li>Mismatch between the document type name in the DOCTYPE declaration and the name of the document element.</li> <li>Mismatched start and end tags.</li> <li>Attempts to insert character data outside the document element.</li> <li>Duplicate attributes with the same name.</li>
</ul>
<p>During Namespace processing, the module can detect the following additional errors:</p>
<ul> <li>Attempts to use PI targets or element or attribute names containing a colon.</li> <li>Attempts to use attributes with names beginning &quot;xmlns&quot;.</li>
</ul>
<p>To ensure full error detection, a program must also invoke the end method when it has finished writing a document:</p>

<pre>  $writer-&gt;startTag('greeting');
  $writer-&gt;characters(&quot;Hello, world!&quot;);
  $writer-&gt;endTag('greeting');
  $writer-&gt;end();
</pre>
<p>This error reporting can catch many hidden bugs in Perl programs that create XML documents; however, if necessary, it can be turned off by providing an UNSAFE parameter:</p>

<pre>  my $writer = XML::Writer-&gt;new(OUTPUT =&gt; $output, UNSAFE =&gt; 1);
</pre> <h3>PRINTING OUTPUT</h3>
<p>If <i>OUTPUT</i> has been set to <i>self</i> and the object has been called in a string context, it'll return the xml document.</p>
<dl> 
<dt>to_string</dt> 
<dd>If <i>OUTPUT</i> has been set to <i>self</i>, calls an implicit &quot;end()&quot; on the document and prints it. Dies if <i>OUTPUT</i> has been set to anything else.</dd>
</dl> <h2>AUTHOR</h2>
<p>David Megginson &lt;david@megginson.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 1999 by Megginson Technologies.</p>
<p>Copyright (c) 2003 Ed Avis &lt;ed@membled.com&gt;</p>
<p>Copyright (c) 2004-2010 Joseph Walton &lt;joe@kafsemo.org&gt;</p>
<p>Redistribution and use in source and compiled forms, with or without modification, are permitted under any circumstances. No warranty.</p> <h2>SEE ALSO</h2>
<p>XML::Parser</p>
