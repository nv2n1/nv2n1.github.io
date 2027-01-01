---
title: "XML::Handler::XMLWriter(3)"
name: "xml-handler-xmlwriter"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-handler-xmlwriter/"
description: "XML::Handler::XMLWriter – a PerlSAX handler for writing readable XML"
---

<p>XML::Handler::XMLWriter – a PerlSAX handler for writing readable XML</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::Parser::PerlSAX;
 use XML::Handler::XMLWriter;
 $my_handler = XML::Handler::XMLWriter-&gt;new( I&lt;OPTIONS&gt; );
 XML::Parser::PerlSAX-&gt;new-&gt;parse(Source =&gt; { SystemId =&gt; 'REC-xml-19980210.xml' },
                                  Handler =&gt; $my_handler);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XML::Handler::XMLWriter&quot; is a PerlSAX handler for writing readable XML (in contrast to Canonical XML, for example). XML::Handler::XMLWriter can be used with a parser to reformat XML, with XML::DOM or XML::Grove to write out XML, or with other PerlSAX modules that generate events.</p>
<p>&quot;XML::Handler::XMLWriter&quot; is intended to be used with PerlSAX event generators and does not perform any checking itself (for example, matching start and end element events). If you want to generate XML directly from your Perl code, use the XML::Writer module. XML::Writer has an easy to use interface and performs many checks to make sure that the XML you generate is well-formed.</p>
<p>&quot;XML::Handler::XMLWriter&quot; is a subclass of &quot;XML::Handler::Subs&quot;. &quot;XML::Handler::XMLWriter&quot; can be further subclassed to alter it's behavior or to add element-specific handling. In the subclass, each time an element starts, a method by that name prefixed with `s_' is called with the element to be processed. Each time an element ends, a method with that name prefixed with `e_' is called. Any special characters in the element name are replaced by underscores. If there isn't a start or end method for an element, the default action is to write the start or end tag. Start and end methods can use the `&quot;print_start_element()&quot;' and `&quot;print_end_element()&quot;' methods to print start or end tags. Subclasses can call the `&quot;print()&quot;' method to write additional output.</p>
<p>Subclassing XML::Handler::XMLWriter in this way is similar to XML::Parser's Stream style.</p>
<p>XML::Handler::Subs maintains a stack of element names, `&quot;$self-&quot;{Names}', and a stack of element nodes, `&quot;$self-&quot;{Nodes}&gt;' that can be used by subclasses. The current element is pushed on the stacks before calling an element-name start method and popped off the stacks after calling the element-name end method.</p>
<p>See XML::Handler::Subs for additional methods.</p>
<p>In addition to the standard PerlSAX handler methods (see PerlSAX for descriptions), XML::Handler::XMLWriter supports the following methods:</p>
<dl> 
<dt>new( <i>OPTIONS</i> )</dt> 
<dd>Creates and returns a new instance of XML::Handler::XMLWriter with the given <i>OPTIONS</i>. Options may be changed at any time by modifying them directly in the hash returned. <i>OPTIONS</i> can be a list of key, value pairs or a hash. The following <i>OPTIONS</i> are supported:</dd>
</dl> <dl> 
<dt>Output</dt> 
<dd>An IO::Handle or one of it's subclasses (such as IO::File), if this parameter is not present and the AsString option is not used, the module will write to standard output.</dd> 
<dt>AsString</dt> 
<dd>Return the generated XML as a string from the `&quot;parse()&quot;' method of the PerlSAX event generator.</dd> 
<dt>Newlines</dt> 
<dd>A true or false value; if this parameter is present and its value is true, then the module will insert an extra newline before the closing delimiter of start, end, and empty tags to guarantee that the document does not end up as a single, long line. If the parameter is not present, the module will not insert the newlines.</dd> 
<dt>IsSGML</dt> 
<dd>A true or false value; if this parameter is present and its value is true, then the module will generate SGML rather than XML.</dd>
</dl> 
<dl> 
<dt>print_start_element($element)</dt> 
<dd>Print a start tag for `$element'. This is the default action for the PerlSAX `&quot;start_element()&quot;' handler, but subclasses may use this if they define a start method for an element.</dd> 
<dt>print_end_element($element)</dt> 
<dd>Prints an end tag for `$element'. This is the default action for the PerlSAX `&quot;end_element()&quot;' handler, but subclasses may use this if they define a start method for an element.</dd> 
<dt>print($output)</dt> 
<dd>Write `$output' to Output and/or append it to the string to be returned. Subclasses may use this to write additional output.</dd>
</dl> <h2>TODO</h2>
<ul> <li>An Elements option that provides finer control over newlines than the Newlines option, where you can choose before and after newline for element start and end tags. Inspired by the Python XMLWriter.</li> <li>Support Doctype and XML declarations.</li>
</ul> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us This module is partially derived from XML::Writer by David Megginson.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>PerlSAX.pod</b>(3)</p>
