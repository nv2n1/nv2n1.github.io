---
title: "SOAP::WSDL::Definitions(3)"
name: "soap-wsdl-definitions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-definitions/"
description: "SOAP::WSDL::Definitions – model a WSDL >definitions< element"
---

<p>SOAP::WSDL::Definitions – model a WSDL &gt;definitions&lt; element</p>  <h2>METHODS</h2> <h3>first_service get_service set_service push_service</h3>
<p>Accessors/Mutators for accessing / setting the &gt;service&lt; child element(s).</p> <h3>find_service</h3>
<p>Returns the service matching the namespace/localname pair passed as arguments.</p>

<pre> my $service = $wsdl-&gt;find_service($namespace, $localname);
</pre> <h3>first_binding get_binding set_binding push_binding</h3>
<p>Accessors/Mutators for accessing / setting the &gt;binding&lt; child element(s).</p> <h3>find_binding</h3>
<p>Returns the binding matching the namespace/localname pair passed as arguments.</p>

<pre> my $binding = $wsdl-&gt;find_binding($namespace, $localname);
</pre> <h3>first_portType get_portType set_portType push_portType</h3>
<p>Accessors/Mutators for accessing / setting the &gt;portType&lt; child element(s).</p> <h3>find_portType</h3>
<p>Returns the portType matching the namespace/localname pair passed as arguments.</p>

<pre> my $portType = $wsdl-&gt;find_portType($namespace, $localname);
</pre> <h3>first_message get_message set_message push_message</h3>
<p>Accessors/Mutators for accessing / setting the &gt;message&lt; child element(s).</p> <h3>find_message</h3>
<p>Returns the message matching the namespace/localname pair passed as arguments.</p>

<pre> my $message = $wsdl-&gt;find_message($namespace, $localname);
</pre> <h3>first_types get_types set_types push_types</h3>
<p>Accessors/Mutators for accessing / setting the &gt;types&lt; child element(s).</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: Definitions.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Definitions.pm $
</pre>
