---
title: "XML::LibXML::PI(3)"
name: "xml-libxml-pi"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-pi/"
description: "XML::LibXML::PI – XML::LibXML Processing Instructions"
---

<p>XML::LibXML::PI – XML::LibXML Processing Instructions</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  # Only methods specific to Processing Instruction nodes are listed here,
  # see the XML::LibXML::Node manpage for other methods
  $pinode-&gt;setData( $data_string );
  $pinode-&gt;setData( name=&gt;string_value [...] );</code></pre><h2>DESCRIPTION</h2>
<p>Processing instructions are implemented with XML::LibXML with read and write access. The PI data is the PI without the PI target (as specified in XML 1.0 [17]) as a string. This string can be accessed with getData as implemented in XML::LibXML::Node.</p>
<p>The write access is aware about the fact, that many processing instructions have attribute like data. Therefore <b>setData()</b> provides besides the DOM spec conform Interface to pass a set of named parameter. So the code segment</p>

<pre>  my $pi = $dom-&gt;createProcessingInstruction(&quot;abc&quot;);
  $pi-&gt;setData(foo=&gt;'bar', foobar=&gt;'foobar');
  $dom-&gt;appendChild( $pi );
</pre>
<p>will result the following PI in the DOM:</p>

<pre>  &lt;?abc foo=&quot;bar&quot; foobar=&quot;foobar&quot;?&gt;
</pre>
<p>Which is how it is specified in the DOM specification. This three step interface creates temporary a node in perl space. This can be avoided while using the <b>insertProcessingInstruction()</b> method. Instead of the three calls described above, the call</p>

<pre>  $dom-&gt;insertProcessingInstruction(&quot;abc&quot;,'foo=&quot;bar&quot; foobar=&quot;foobar&quot;');
</pre>
<p>will have the same result as above.</p>
<p>XML::LibXML::PI's implementation of <b>setData()</b> documented below differs a bit from the standard version as available in XML::LibXML::Node:</p>
<dl> 
<dt>setData</dt> 
<dd> <pre>  $pinode-&gt;setData( $data_string );
  $pinode-&gt;setData( name=&gt;string_value [...] );
    </pre> <p>This method allows one to change the content data of a PI. Additionally to the interface specified for DOM Level2, the method provides a named parameter interface to set the data. This parameter list is converted into a string before it is appended to the PI.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
