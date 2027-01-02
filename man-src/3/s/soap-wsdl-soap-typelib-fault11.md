---
title: "SOAP::WSDL::SOAP::Typelib::Fault11(3)"
name: "soap-wsdl-soap-typelib-fault11"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-soap-typelib-fault11/"
description: "SOAP::WSDL::SOAP::Typelib::Fault11 – SOAP 1.1 Fault class"
---

<p>SOAP::WSDL::SOAP::Typelib::Fault11 – SOAP 1.1 Fault class</p> <h2>DESCRIPTION</h2>
<p>Models a SOAP 1.1 Fault.</p>
<p>SOAP::WSDL::SOAP::Typelib::Fault11 objects are false in boolean context and serialize to XML on stringification.</p>
<p>This means you can do something like:</p>

<pre> my $soap = SOAP::WSDL::Client-&gt;new();
 # ...
 my $result = $soap-&gt;call($method, $data);
 if (not $result) {
     die &quot;Error calling SOAP method: &quot;, $result-&gt;get_faultstring();
 }
</pre> <h2>METHODS</h2> <h3>get_faultcode / set_faultcode</h3>
<p>Getter/setter for object's faultcode property.</p> <h3>get_faultstring / set_faultstring</h3>
<p>Getter/setter for object's faultstring property.</p> <h3>get_faultactor / set_faultactor</h3>
<p>Getter/setter for object's faultactor property.</p> <h3>get_detail / set_detail</h3>
<p>Getter/setter for detail object's detail property.</p>
<p>The detail element is a SOAP::WSDL::SOAP::Typelib::Fault11Detail object. This class is automatically loaded when using SOAP::WSDL::SOAP::Typelib::Fault11, so you can't <b>use</b> it separately.</p>
<p>Any string or object not of this class will be automatically wrapped into a detail object.</p>
<p>Note that passing a list of detail object is currently not supported (though the SOAP1.1 note allows this).</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 Martin Kutter. All rights reserved.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: Fault11.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/SOAP/Typelib/Fault11.pm $
</pre>
