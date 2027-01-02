---
title: "Pod::WSDL::Writer(3)"
name: "pod-wsdl-writer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-wsdl-writer/"
description: "Pod::WSDL::Writer – Writes XML output for Pod::WSDL (internal use only)"
---

<p>Pod::WSDL::Writer – Writes XML output for Pod::WSDL (internal use only)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::WSDL::Writer;
  my $wr = new Pod::WSDL::Writer(pretty =&gt; 1, withDocumentation =&gt; 1);</code></pre><h2>DESCRIPTION</h2>
<p>This module is used internally by Pod::WSDL. By using AUTOLOADing it delegates all unknown methods to XML::Writer. It is unlikely that you have to interact directly with it. If that is the case, take a look at the code, it is rather simple.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new Pod::WSDL::Writer. The method can take two parameters &quot;pretty&quot; with a true value triggers pretty printing of the WSDL output. &quot;withDocumentation&quot; with a true value produces a WSDL docuemnt containing documentation for types and methods.</p> <h3>wrNewLine</h3>
<p>Has XML::Writer write a newline</p> <h3>wrElem</h3>
<p>Has XML::Writer write an Element. The first argument is one of (empty|start|end), to write an empty element, a start or an end tag. The second argument signifies the name of the tag. All further arguments are attributes of the tag (does not work, when first argument is 'end')</p> <h3>wrDoc</h3>
<p>Writes the string passed to the method as a &lt;wsdl:documentation&gt; Element</p> <h3>registerWrittenFaultMessage</h3>
<p>There needs to be only one fault message per fault type. Here the client class can register fault types already written. The fault name is passed as the single argument to this method.</p> <h3>faultMessageWritten</h3>
<p>Counterpart to registerWrittenFaultMessage. The client can ask if a fault message has already written. The fault name is passed as the single argument to this method.</p> <h3>output</h3>
<p>Returns XML output.</p> <h2>EXTERNAL DEPENDENCIES</h2>
<pre>  XML::Writer
</pre> <h2>EXAMPLES</h2>
<p>see Pod::WSDL</p> <h2>BUGS</h2>
<p>see Pod::WSDL</p> <h2>TODO</h2>
<p>see Pod::WSDL</p> <h2>SEE ALSO</h2>
<pre>  Pod::WSDL
</pre> <h2>AUTHOR</h2>
<p>Tarek Ahmed, &lt;bloerch -the character every email address contains- oelbsk.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Tarek Ahmed</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
