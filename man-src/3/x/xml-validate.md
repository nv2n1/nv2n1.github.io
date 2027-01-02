---
title: "XML::Validate(3)"
name: "xml-validate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-validate/"
description: "XML::Validate – an XML validator factory"
---

<p>XML::Validate – an XML validator factory</p> <h2>SYNOPSIS</h2>
<pre><code>  my $validator = new XML::Validate(Type =&gt; 'LibXML');
  
  if ($validator-&gt;validate($xml)) {
    print "Document is valid\n";
  } else {
    print "Document is invalid\n";
    my $message = $validator-&gt;last_error()-&gt;{message};
    my $line = $validator-&gt;last_error()-&gt;{line};
    my $column = $validator-&gt;last_error()-&gt;{column};
    print "Error: $message at line $line, column $column\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>XML::Validate is a generic interface to different XML validation backends. For a list of backend included with this distribution see the README.</p>
<p>If you want to write your own backends, the easiest way is probably to subclass XML::Validate::Base. Look at the existing backends for examples.</p> <h2>METHODS</h2>
<dl> 
<dt>new(Type =&gt; $type, Options =&gt; \%options)</dt> 
<dd>Returns a new XML::Validate parser object of type $type. For available types see README or use 'BestAvailable' (see &quot;BEST AVAILABLE&quot;). <p>The optional argument Options can be used to supply a set of key-value pairs to the backend parser. See the documentation for individual backends for details of these options.</p> </dd> 
<dt>validate($xml_string)</dt> 
<dd>Attempts a validating parse of the XML document $xml_string and returns a true value on success, or undef otherwise. If the parse fails, the error can be inspected using &quot;last_error&quot;. <p>Note that documents which don't specify a DTD or schema will be treated as valid.</p> <p>For DOM-based parsers, the DOM may be accessed by instantiating the backend module directly and calling the &quot;last_dom&quot; method - consult the documentation of the specific backend modules. Note that this isn't formally part of the XML::Validate interface as non-DOM-based validators may added at some point.</p> </dd> 
<dt><b>last_error()</b></dt> 
<dd>Returns the error from the last validate call. This is a hash ref with the following fields:</dd>
</dl> <ul> <li>message</li> <li>line</li> <li>column</li>
</ul> <p>Note that the error gets cleared at the beginning of each &quot;validate&quot; call.</p> <dl> 
<dt><b>type()</b></dt> 
<dd>Returns the type of backend being used.</dd> 
<dt><b>version()</b></dt> 
<dd>Returns the version of the backend</dd>
</dl> <h2>ERROR REPORTING</h2>
<p>When a call to validate fails to parse the document, the error may be retrieved using last_error.</p>
<p>On errors not related to the XML parsing methods will throw exceptions. Wrap calls with eval to catch them.</p> <h2>BEST AVAILABLE</h2>
<p>The BestAvailable backend type will check which backends are available and give you the &quot;best&quot; of those. For the default order of preference see the README with this distribution, but this can be changed with the option PrioritisedList.</p>
<p>If Xerces and LibXML are available the following code will give you a LibXML backend:</p>

<pre>  my $validator = new XML::Validate(
      Type =&gt; 'BestAvailable',
      Options =&gt; { PrioritisedList =&gt; [ qw( MSXML LibXML Xerces ) ] },
  );
</pre> <h2>KNOWN ISSUES</h2>
<p>There is a bug in versions 1.57 and 1.58 of XML::LibXML that causes an issue related to DTD loading. When a base parameter is used in conjunction with the load_ext_dtd method the base parameter is ignored and the current directory is used as the base parameter. In other words, when validating XML with LibXML any base parameter option will be ignored, which may result in unexpected DTD loading errors. This was reported as bug on November 30th 2005 and the bug report can be viewed here http://rt.cpan.org/Public/Bug/Display.html?id=16213</p> <h2>VERSION</h2>
<p>$Revision: 1.25 $ on $Date: 2006/04/19 10:16:19 $ by $Author: mattheww $</p> <h2>AUTHOR</h2>
<p>Nathan Carr, Colin Robertson</p>
<p>&lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL. See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
