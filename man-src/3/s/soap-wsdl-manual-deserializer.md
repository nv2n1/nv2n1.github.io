---
title: "SOAP::WSDL::Manual::Deserializer(3)"
name: "soap-wsdl-manual-deserializer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-manual-deserializer/"
description: "SOAP::WSDL::Manual::Deserializer – Deserializer classes"
---

<p>SOAP::WSDL::Manual::Deserializer – Deserializer classes</p> <h2>DESERIALIZER CLASSES</h2>
<p>Deserializer classes convert SOAP messages to perl data structures.</p>
<p>SOAP::WSDL comes with several builtin serializer classes:</p>
<ul> <li>SOAP::WSDL::Deserializer::XSD <p>Creates SOAP::WSDL::XSD objects from SOAP messages. Default deserializer for generated interfaces and SOAP::WSDL::Client.</p> </li> <li>SOAP::WSDL::Deserializer::Hash <p>Creates perl hash structures from SOAP messages.</p> </li> <li>SOAP::WSDL::Deserializer::SOM <p>Creates SOAP::SOM objects from SOAP messages. Default deserializer for SOAP::WSDL.</p> <p>See SOAP::Lite for more information on SOAP::SOM objects.</p> </li>
</ul> <h2>WRITING YOUR OWN DESERIALIZER</h2>
<p>See SOAP::WSDL::Factory::Deserializer.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p>
