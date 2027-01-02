---
title: "XML::SimpleObject(3)"
name: "xml-simpleobject"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-simpleobject/"
description: "XML::SimpleObject – Perl extension allowing a simple object representation of a parsed XML::Parser tree."
---

<p>XML::SimpleObject – Perl extension allowing a simple object representation of a parsed XML::Parser tree.</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::SimpleObject;
  # Construct with the key/value pairs as argument; this will create its 
  # own XML::Parser object.
  my $xmlobj = new XML::SimpleObject(XML =&gt; $XML, ErrorContext =&gt; 2);
  # ... or construct with the parsed tree as the only argument, having to 
  # create the XML::Parser object separately.
  my $parser = new XML::Parser (ErrorContext =&gt; 2, Style =&gt; "Tree");
  my $xmlobj = new XML::SimpleObject ($parser-&gt;parse($XML));
  my $filesobj = $xmlobj-&gt;child("files")-&gt;child("file");
  $filesobj-&gt;name;
  $filesobj-&gt;value;
  $filesobj-&gt;attribute("type");
  
  %attributes    = $filesobj-&gt;attributes;
  @children      = $filesobj-&gt;children;
  @some_children = $filesobj-&gt;children("some");
  @chilren_names = $filesobj-&gt;children_names;</code></pre><h2>DESCRIPTION</h2>
<p>This is a short and simple class allowing simple object access to a parsed XML::Parser tree, with methods for fetching children and attributes in as clean a manner as possible. My apologies for further polluting the XML:: space; this is a small and quick module, with easy and compact usage. See XML::SimpleObject::LibXML for the same interface for XML::LibXML.</p> <h2>USAGE</h2>
<dl> 
<dt>$xmlobj = new XML::SimpleObject($parser-&gt;parse($XML))</dt> 
<dd>$parser is an XML::Parser object created with Style &quot;Tree&quot;:  <pre>    my $parser = new XML::Parser (ErrorContext =&gt; 2, Style =&gt; &quot;Tree&quot;);
    </pre> <p>After creating $xmlobj, this object can now be used to browse the XML tree with the following methods.</p> </dd> 
<dt>$xmlobj-&gt;child('NAME')</dt> 
<dd>This will return a new XML::SimpleObject object using the child element NAME.</dd> 
<dt>$xmlobj-&gt;children('NAME')</dt> 
<dd>Called with an argument NAME, <b>children()</b> will return an array of XML::SimpleObject objects of element NAME. Thus, if $xmlobj represents the top-level XML element, 'children' will return an array of all elements directly below the top-level that have the element name NAME.</dd> 
<dt>$xmlobj-&gt;children</dt> 
<dd>Called without arguments, '<b>children()</b>' will return an array of XML::SimpleObject s for all children elements of $xmlobj. These are not in the order they occur in <br/> the XML document.</dd> 
<dt>$xmlobj-&gt;children_names</dt> 
<dd>This will return an array of all the names of child elements for $xmlobj. You can use this to step through all the children of a given element (see EXAMPLES). Each name will occur only once, even if multiple children exist with that name.</dd> 
<dt>$xmlobj-&gt;value</dt> 
<dd>If the element represented by $xmlobj contains any PCDATA, this method will return that text data.</dd> 
<dt>$xmlobj-&gt;attribute('NAME')</dt> 
<dd>This returns the text for an attribute NAME of the XML element represented by $xmlobj.</dd> 
<dt>$xmlobj-&gt;attributes</dt> 
<dd>This returns a hash of key/value pairs for all elements in element $xmlobj.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Given this XML document:</p>

<pre>  &lt;files&gt;
    &lt;file type=&quot;symlink&quot;&gt;
      &lt;name&gt;/etc/dosemu.conf&lt;/name&gt;
      &lt;dest&gt;dosemu.conf-drdos703.eval&lt;/dest&gt;
    &lt;/file&gt;
    &lt;file&gt;
      &lt;name&gt;/etc/passwd&lt;/name&gt;
      &lt;bytes&gt;948&lt;/bytes&gt;
    &lt;/file&gt;
  &lt;/files&gt;
</pre>
<p>You can then interpret the tree as follows:</p>

<pre>  my $parser = new XML::Parser (ErrorContext =&gt; 2, Style =&gt; &quot;Tree&quot;);
  my $xmlobj = new XML::SimpleObject ($parser-&gt;parse($XML));
  print &quot;Files: \n&quot;;
  foreach my $element ($xmlobj-&gt;child(&quot;files&quot;)-&gt;children(&quot;file&quot;))
  {
    print &quot;  filename: &quot; . $element-&gt;child(&quot;name&quot;)-&gt;value . &quot;\n&quot;;
    if ($element-&gt;attribute(&quot;type&quot;))
    {
      print &quot;    type: &quot; . $element-&gt;attribute(&quot;type&quot;) . &quot;\n&quot;;
    }
    print &quot;    bytes: &quot; . $element-&gt;child(&quot;bytes&quot;)-&gt;value . &quot;\n&quot;;
  }
</pre>
<p>This will output:</p>

<pre>  Files:
    filename: /etc/dosemu.conf
      type: symlink
      bytes: 20
    filename: /etc/passwd
      bytes: 948
</pre>
<p>You can use '<b>children()</b>' without arguments to step through all children of a given element:</p>

<pre>  my $filesobj = $xmlobj-&gt;child(&quot;files&quot;)-&gt;child(&quot;file&quot;);
  foreach my $child ($filesobj-&gt;children) {
    print &quot;child: &quot;, $child-&gt;name, &quot;: &quot;, $child-&gt;value, &quot;\n&quot;;
  }
</pre>
<p>For the tree above, this will output:</p>

<pre>  child: bytes: 20
  child: dest: dosemu.conf-drdos703.eval
  child: name: /etc/dosemu.conf
</pre>
<p>Using '<b>children_names()</b>', you can step through all children for a given element:</p>

<pre>  my $filesobj = $xmlobj-&gt;child(&quot;files&quot;);
  foreach my $childname ($filesobj-&gt;children_names) {
      print &quot;$childname has children: &quot;;
      print join (&quot;, &quot;, $filesobj-&gt;child($childname)-&gt;children_names), &quot;\n&quot;;
  }
</pre>
<p>This will print:</p>

<pre>    file has children: bytes, dest, name
</pre>
<p>By always using '<b>children()</b>', you can step through each child object, retrieving them with '<b>child()</b>'.</p> <h2>AUTHOR</h2>
<p>Dan Brian &lt;dbrian@brians.org&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), XML::Parser.</p>
