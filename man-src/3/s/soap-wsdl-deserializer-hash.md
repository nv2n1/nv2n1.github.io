---
title: "SOAP::WSDL::Deserializer::Hash(3)"
name: "soap-wsdl-deserializer-hash"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-deserializer-hash/"
description: "SOAP::WSDL::Deserializer::Hash – Deserializer SOAP messages into perl hash refs"
---

<p>SOAP::WSDL::Deserializer::Hash – Deserializer SOAP messages into perl hash refs</p> <h2>SYNOPSIS</h2>
<pre><code> use SOAP::WSDL;
 use SOAP::WSDL::Deserializer::Hash;</code></pre><h2>DESCRIPTION</h2>
<p>Deserializer for creating perl hash refs as result of a SOAP call.</p> <h3>Output structure</h3>
<p>The XML structure is converted into a perl data structure consisting of hash and or list references. List references are used for holding array data.</p>
<p>SOAP::WSDL::Deserializer::Hash creates list references always at the maximum depth possible.</p>
<p>Examples:</p>

<pre> XML:
 &lt;MyDataArray&gt;
    &lt;MyData&gt;1&lt;/MyData&gt;
    &lt;MyData&gt;1&lt;/MyData&gt;
 &lt;/MyDataArray&gt;
 Perl:
 {
     MyDataArray =&gt; {
         MyData =&gt; [ 1, 1 ]
     }
 }
 XML:
 &lt;DeepArray&gt;
    &lt;MyData&gt;&lt;int&gt;1&lt;int&gt;/MyData&gt;
    &lt;MyData&gt;&lt;int&gt;1&lt;int&gt;/MyData&gt;
 &lt;/DeepArray&gt;
 Perl:
 {
     MyDataArray =&gt; {
         MyData =&gt; [
            { int =&gt; 1 },
            { int =&gt; 1 }
         ]
     }
 }
</pre>
<p>List reference creation is triggered by the second occurrence of an element. XML Array types with one element only will not be represented as list references.</p> <h2>USAGE</h2>
<p>All you need to do is to use SOAP::WSDL::Deserializer::Hash.</p>
<p>SOAP::WSDL::Deserializer::Hash autoregisters itself for SOAP1.1 messages</p>
<p>You may register SOAP::WSDLDeserializer::Hash for other SOAP Versions by calling</p>

<pre> SOAP::Factory::Deserializer-&gt;register('1.2',
    SOAP::WSDL::Deserializer::Hash)
</pre> <h2>Limitations</h2>
<ul> <li>Namespaces <p>All namespaces are ignored.</p> </li> <li>XML attributes <p>All XML attributes are ignored.</p> </li>
</ul> <h3>Differences from other SOAP::WSDL::Deserializer classes</h3>
<dl> 
<dt>•</dt> 
<dd>generate_fault <p>SOAP::WSDL::Deserializer::Hash will die with a SOAP::WSDL::Fault11 object when a parse error appears</p> </dd>
</dl> <h2>METHODS</h2> <h3>deserialize</h3>
<p>Deserializes the message.</p> <h3>generate_fault</h3>
<p>Generates a SOAP::WSDL::SOAP::Typelib::Fault11 object and returns it.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2008 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself.</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: Hash.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Deserializer/Hash.pm $
</pre>
