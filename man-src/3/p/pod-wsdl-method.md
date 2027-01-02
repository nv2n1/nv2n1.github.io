---
title: "Pod::WSDL::Method(3)"
name: "pod-wsdl-method"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-wsdl-method/"
description: "Pod::WSDL::Method – Represents a method in Pod::WSDL (internal use only)"
---

<p>Pod::WSDL::Method – Represents a method in Pod::WSDL (internal use only)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::WSDL::Method;
  my $m = new Pod::WSDL::Method(name =&gt; 'mySub', writer =&gt; 'myWriter', doc =&gt; new Pod::WSDL::Doc($docStr), return =&gt; new Pod::WSDL::Return($retStr));</code></pre><h2>DESCRIPTION</h2>
<p>This module is used internally by Pod::WSDL. It is unlikely that you have to interact directly with it. If that is the case, take a look at the code, it is rather simple.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new Pod::WSDL::Method.</p> <h3>Parameters</h3>
<ul> <li>name - name of the method, mandatory</li> <li>doc - a Pod::WSDL::Doc object, can be omitted, use method doc later</li> <li>return - a Pod::WSDL::Return object, can be omitted, use method return later</li> <li>params - ref to array of Pod::WSDL::Param objects, can be omitted, use <b>addParam()</b> later</li> <li>faults - ref to array of Pod::WSDL::Fault objects, can be omitted, use <b>addFault()</b> later</li> <li>oneway - if true, method is a one way operation</li> <li>writer - XML::Writer-Object for output, mandatory</li>
</ul> <h3>addParam</h3>
<p>Add a Pod::WSDL::Param object to Pod::WSDL::Method</p> <h3>addFault</h3>
<p>Add a Pod::WSDL::Fault object to Pod::WSDL::Method</p> <h3>return</h3>
<p>Get or Set the Pod::WSDL::Return object for Pod::WSDL::Method</p> <h3>doc</h3>
<p>Get or Set the Pod::WSDL::Doc object for Pod::WSDL::Method</p> <h3>requestName</h3>
<p>Get name for request in XML output</p> <h3>responseName</h3>
<p>Get name for response in XML output</p> <h3>writeBindingOperation</h3>
<p>Write operation child for binding element in XML output</p> <h3>writeMessages</h3>
<p>Write message elements in XML output</p> <h3>writePortTypeOperation</h3>
<p>Write operation child for porttype element in XML output</p> <h2>EXTERNAL DEPENDENCIES</h2>
<pre>  [none]
</pre> <h2>EXAMPLES</h2>
<p>see Pod::WSDL</p> <h2>BUGS</h2>
<p>see Pod::WSDL</p> <h2>TODO</h2>
<p>see Pod::WSDL</p> <h2>SEE ALSO</h2>
<pre>  Pod::WSDL :-)
</pre> <h2>AUTHOR</h2>
<p>Tarek Ahmed, &lt;bloerch -the character every email address contains- oelbsk.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Tarek Ahmed</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
