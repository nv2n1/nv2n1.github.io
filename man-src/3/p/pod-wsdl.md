---
title: "Pod::WSDL(3)"
name: "pod-wsdl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-wsdl/"
description: "Pod::WSDL – Creates WSDL documents from (extended) pod"
---

<p>Pod::WSDL – Creates WSDL documents from (extended) pod</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::WSDL;
  my $pod = new Pod::WSDL(source =&gt; 'My::Server', 
    location =&gt; 'http://localhost/My/Server',
    pretty =&gt; 1,
    withDocumentation =&gt; 1);
  print $pod-&gt;WSDL;</code></pre><h2>DESCRIPTION - How to use Pod::WSDL</h2> <h3>Parsing the pod</h3>
<p>How does Pod::WSDL work? If you instantiate a Pod::WSDL object with the name of the module (or the path of the file, or an open filehandle) providing the web service like this</p>

<pre>  my $pwsdl = new Pod::WSDL(source =&gt; 'My::Module', 
        location =&gt; 'http://my.services.location/on/the/web');
</pre>
<p>Pod::WSDL will try to find &quot;My::Module&quot; in @INC, open the file, parse it for WSDL directives and prepare the information for WSDL output. By calling</p>

<pre>  $pwsdl-&gt;WSDL;
</pre>
<p>Pod::WSDL will output the WSDL document. That's it.</p>
<p>When using Pod::WSDL, the parser expects you to do the following:</p>
<ul> <li>Put the pod directly above the subroutines which the web service's client is going to call. There may be whitespace between the pod and the sub declaration but nothing else.</li> <li>Use the &quot;=begin&quot;/&quot;=end&quot; respectively the &quot;=for&quot; directives according to standard pod: anything between &quot;=begin WSDL&quot; and &quot;=end&quot; will be treated as pod. Anything composing a paragraph together with &quot;=for WSDL&quot; will be treated as pod.</li>
</ul>
<p>Any subroutine not preceded by WSDL pod will be left unmentioned. Any standard pod will be ignored (though, for an exception to this, see the section on own complex types below).</p>
<p>The individual instructions for Pod::WSDL always begin with a keyword, like &quot;_RETURN&quot; or &quot;_DOC&quot; or &quot;_FAULT&quot;. After this different things may follow, according to the specific type of instruction. The instruction may take one or more lines - everything up to the next line beginning with a keyword or the end of the pod is belonging to the current instruction.</p> <h3>Describing Methods</h3>
<p>How do we use Pod::WSDL? In describing a web service's method we have to say something about parameters, return values and faults. In addition you might want to add some documentation to these items and to the method itself.</p>
<p><i>Parameters</i></p>
<p>WSDL differentiates between in-, out- and inout-parameters, so we do that, too. A different matter is the question, if the client can do this too, but now we are talking about possibilities, not actualities.</p>
<p>The pod string describing a parameter has the structure</p>

<pre>  (_IN|_OUT|_INOUT) NAME ($|@)TYPE DESCRIPTION
</pre>
<p>like</p>

<pre>  _IN foo $string This is a foo
</pre>
<p>or</p>

<pre>  _INOUT bar @bar An array of bars
</pre>
<p>You will easily guess what &quot;_IN&quot;, &quot;_OUT&quot; and &quot;_INOUT&quot; stand for so we can move on. &quot;NAME&quot; is the name of your parameter. It does not have any real function (the order of the parameters being the only important thing) but it is nice to have it since in a WSDL document the parameters need to have names. So instead of having Pod::WSDL automatically generate cryptic names (it cannot do that right now) be nice to the client and use some sensible name. The &quot;TYPE&quot; of the parameters can be any of the xsd (schema) standard types (see [5]) or a type of your own creation. The &quot;$&quot; resp. &quot;@&quot; symbols tell Pod::WSDL and your client if it is a scalar or array parameter. Everything following the type up to the next instruction is treated as the parameter's documentation. If you call the constructor of Pod::WSDL with the argument &quot;withDocumentation =&gt; 1&quot;, it will be added to the WSDL.</p>
<p><i>Return Values</i></p>
<p>Return values work like parameters but since in WSDL there is provision for only one return value (you have (in)out parameters, or can return arrays if that isn't enough), you do not need to give them a name. Pod::WSDL will automatically call them 'Return' in the WSDL document. So, the structure of &quot;_RETURN&quot; instructions is</p>

<pre>  _RETURN ($|@)TYPE DESCRIPTION
</pre>
<p>as in</p>

<pre>  _RETURN $string Returns a string
</pre>
<p>The pod for one method may only have one &quot;_RETURN&quot; instruction. If you don't specify a &quot;_RETURN&quot; instruction, Pod::WSDL will assume that you return void. Of course the perl subroutine still will return something, but your web service won't. To make this clear Pod::WSDL generates an empty response message for this.</p>
<p>If you want some method to be a one way operation (see [4], ch. 2.4.1), say so by using the instruction &quot;_ONEWAY&quot; in the pod. In this case no response message will be generated and a &quot;_RETURN&quot; instruction will be ignored.</p>
<p><i>Faults</i></p>
<p>SOAP faults are usually translated into exceptions in languages like Java. If you set up a web service using SOAP::Lite, SOAP will trap your dying program and generate a generic fault using the message of &quot;die&quot;. It is also possible to access SOAP::Lite's SOAP::Fault directly if you want more control - but this is not our issue. If you want to use custom-made fault messages of your own, define them in &quot;_FAULT&quot; instructions, which look like this:</p>

<pre>  _FAULT TYPE DESCRIPTION
</pre>
<p>An example could be the following:</p>

<pre>  _FAULT My::Fault If anything goes wrong
</pre>
<p>Since you probably won't return an array of fault objects, you do not need to use the &quot;($|@)&quot; tokens. Just say that you return a fault, declare its type and add an optional description.</p>
<p>As with parameters (but in contrary to &quot;_RETURN&quot; instructions) you can declare as many &quot;_FAULT&quot; instructions as you like, providing for different exception types your method might throw.</p>
<p><i>Method Documentation</i></p>
<p>Method documentation is easily explained. Its structure is</p>

<pre>  _DOC Here comes my documentation ...
</pre>
<p>That's it. Use several lines of documentation if you like. If you instantiate the Pod::WSDL object with the parameter &quot;withDocumentation =&gt; 1&quot;, it will be written into the WSDL document.</p> <h3>Describing Modules - Using Own Complex Types</h3>
<p>Quite often it will be the case that you have to use complex types as parameters or return values. One example of this we saw when talking about faults: you might want to create custom fault types (exceptions) of your own to fullfill special needs in the communication between web service and client. But of course you also might simply want to pass a complex parameter like a address object containing customer data to your application. WSDL provides the means to describe complex types borrowing the xsd schema syntax. Pod::WSDL makes use of this by allowing you to add WSDL pod to your own types. Assuming you have some own type like</p>

<pre>  package My::Type;
  sub new {
    bless {
      foo =&gt; 'foo',
      bar =&gt; -1
    }, $_[0];
  }
  1;
</pre>
<p>simply describe the keys of your blessed hash like this.</p>

<pre>  =begin WSDL
    _ATTR foo $string A foo
    _ATTR bar $integer And a bar
  =end WSDL
</pre>
<p>Put this pod anywhere within the package My::Type. Pod::WSDL will find it (if it is in @INC), parse it and integrate it into the WSDL document. The &quot;_ATTR&quot; instruction works exactly as the &quot;_IN&quot;, &quot;_OUT&quot; and &quot;_INOUT&quot; instructions for methods (see above).</p>
<p>If you initialize the Pod::WSDL object using &quot;withDocumentation =&gt; 1&quot;, Pod::WSDL will look for standard pod in the module, parse it using Pod::Text and put it into the WSDL document.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Instantiates a new Pod::WSDL.</p>
<p><i>Parameters</i></p>
<ul> <li>source - Name of the source file, package of the source module or file handle on source file for which the WSDL shall be generated. This source must contain specialized Pod tags. So, if your source is '/some/directory/modules/Foo/Bar.pm' with package declaration 'Foo::Bar', source may be '/some/directory/modules/Foo/Bar.pm' or 'Foo::Bar' (in which case '/some/directory/modules' has to be in @INC) or an open file handle on the file. Right?</li> <li>location - Target namespace for the WSDL, usually the full URL of your webservice's proxy.</li> <li>pretty - Pretty print WSDL, if true. Otherwise the WSDL will come out in one line. The software generating the client stubs might not mind, but a person reading the WSDL will!</li> <li>withDocumentation - If true, put available documentation in the WSDL (see &quot;Pod Syntax&quot; above). For used own complex types ('modules') this will be the output of Pod::Text on these modules. The software generating the client stubs might give a damn, but a person reading the WSDL won't!</li>
</ul> <h3>WSDL</h3>
<p>Returns WSDL as string.</p>
<p><i>Parameters</i></p>
<ul> <li>pretty - Pretty print WSDL, if true. Otherwise the WSDL will come out in one line. The software generating the client stubs might not mind, but a person reading the WSDL will!</li> <li>withDocumentation - If true, put available documentation in the WSDL (see &quot;Pod Syntax&quot; above). For used own complex types ('modules') this will be the output of Pod::Text on these modules. The software generating the client stubs might give a damn, but a person reading the WSDL won't!</li>
</ul> <h3>addNamespace</h3>
<p>Adds a namespace. Will be taken up in WSDL's definitions element.</p>
<p><i>Parameters</i></p>
<dl> 
<dt>1.</dt> 
<dd>URI of the namespace</dd> 
<dt>2.</dt> 
<dd>Declarator of the namespace</dd>
</dl> <h2>EXTERNAL DEPENDENCIES</h2>
<pre>  Carp
  XML::Writer
  IO::Scalar
  Pod::Text
</pre>
<p>The test scripts use</p>

<pre>  XML::XPath
</pre> <h2>EXAMPLES</h2>
<p>see the *.t files in the distribution</p> <h2>BUGS</h2>
<p>Please send me any bug reports, I will fix them or mention the bugs here :-)</p> <h2>TODO</h2> <h3>Describe Several Signatures for one Method</h3>
<p>Of course, one subroutine declaration might take a lot of different sets of parameters. In Java or C++ you would have to have several methods with different signatures. In perl you fix this within the method. So why not put several WSDL pod blocks above the method so the web service's client can handle that.</p> <h3>Implement a Better Parsing of the pod</h3>
<p>Right know, the pod is found using some rather complex regular expressions. This is evil and will certainly fail in some situations. So, an issue on top of the fixme list is to switch to regular parsing. I'm not sure if I can use Pod::Parser since I need the sub declaration outside the pod, too.</p> <h3>Handle Several Package Declarations in One File</h3>
<p>So far, Pod::WSDL assumes a one to one relation between packages and files. If it meets several package declarations in one file, it will fail some way or the other. For most uses, one package in one file will presumably suffice, but it would be nice to be able to handle the other cases, too.</p> <h3>Handle Array based blessed References</h3>
<p>Array based blessed references used for complex types are something of a problem.</p> <h3>Get Information on Complex Types from Somewhere Else</h3>
<p>If you use complex types for parameters that are not your own (we assume, that the module containing the web service always is your own), you might not be able to put the WSDL pod into the module files. So why not fetch it from somewhere else like a configuration file?</p> <h3>Integrate Pod::WSDL with SOAP::Lite</h3>
<p>With Axis, you simply call the web service's URL with the parameter '?wsdl' and you get the WSDL document. It would be nice to be able to do this with SOAP::Lite, too.</p> <h3>Implement Non RPC Style Messages</h3>
<p>Pod::WSDL writes WSDL documents in encoded RPC style. It should be able to generate literal RPC and document styles, too.</p> <h2>REFERENCES</h2>
<p>[1] &lt;http://ws.apache.org/axis/&gt;</p>
<p>[2] &lt;http://search.cpan.org/~kbrown/SOAP-0.28/&gt;</p>
<p>[3] &lt;http://search.cpan.org/~byrne/SOAP-Lite-0.65_5/&gt;</p>
<p>[4] &lt;http://www.w3.org/TR/wsdl.html&gt;</p>
<p>[5] &lt;http://www.w3.org/TR/xmlschema-2/&gt;</p> <h2>SEE ALSO</h2>
<pre>  http://ws.apache.org/axis/
  http://search.cpan.org/~kbrown/SOAP-0.28/
  http://search.cpan.org/~byrne/SOAP-Lite-0.65_5/
  http://www.w3.org/TR/wsdl
  
  WSDL::Generator (a different way to do it)
  SOAP::WSDL (the client side)
  SOAP::Clean::WSDL (I have not tried this)
</pre> <h2>AUTHOR</h2>
<p>Tarek Ahmed, &lt;bloerch -the character every email address contains- oelbsk.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Tarek Ahmed</p>
<p>This library is alpha software and comes with no warranty whatsoever. It is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
