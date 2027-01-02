---
title: "SOAP::WSDL::Factory::Transport(3)"
name: "soap-wsdl-factory-transport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-factory-transport/"
description: "SOAP::WSDL::Factory::Transport – Factory for retrieving transport objects"
---

<p>SOAP::WSDL::Factory::Transport – Factory for retrieving transport objects</p> <h2>SYNOPSIS</h2>
<pre><code> # from SOAP::WSDL::Client:
 $transport = SOAP::WSDL::Factory::Transport-&gt;get_transport( $url, @opt );
 # in transport class:
 package MyWickedTransport;
 use SOAP::WSDL::Factory::Transport;
 # register class as transport module for httpr and https
 # (httpr is "reliable http", a protocol developed by IBM).
 SOAP::WSDL::Factory::Transport-&gt;register( 'httpr' , __PACKAGE__ );
 SOAP::WSDL::Factory::Transport-&gt;register( 'https' , __PACKAGE__ );</code></pre><h2>DESCRIPTION</h2>
<p>SOAP::WSDL::Transport serves as factory for retrieving transport objects for SOAP::WSDL.</p>
<p>The actual work is done by specific transport classes.</p>
<p>SOAP::WSDL::Transport tries to load one of the following classes:</p>
<ul> <li>the class registered for the scheme via <b>register()</b></li> <li>the SOAP::Lite class matching the scheme</li> <li>the SOAP::WSDL class matching the scheme</li>
</ul> <h2>METHODS</h2> <h3>register</h3>
<pre> SOAP::WSDL::Transport-&gt;register('https', 'MyWickedTransport');
</pre>
<p>Globally registers a class for use as transport class.</p> <h3>proxy</h3>
<pre> $trans-&gt;proxy('http://soap-wsdl.sourceforge.net');
</pre>
<p>Sets the proxy (endpoint).</p>
<p>Returns the transport for this protocol.</p> <h3>set_transport</h3>
<p>Sets the current transport object.</p> <h3>get_transport</h3>
<p>Gets the current transport object.</p> <h2>WRITING YOUR OWN TRANSPORT CLASS</h2> <h3>Registering a transport class</h3>
<p>Transport classes must be registered with SOAP::WSDL::Factory::Transport.</p>
<p>This is done by executing the following code where $scheme is the URL scheme the class should be used for, and $module is the class' module name.</p>

<pre> SOAP::WSDL::Factory::Transport-&gt;register( $scheme, $module);
</pre>
<p>To auto-register your transport class on loading, execute <b>register()</b> in your tranport class (see SYNOPSIS above).</p>
<p>Multiple protocols or multiple classes are registered by multiple calls to <b>register()</b>.</p> <h3>Transport plugin package layout</h3>
<p>You may only use transport classes whose name is either the module name or the module name with '::Client' appended.</p> <h3>Methods to implement</h3>
<p>Transport classes must implement the interface required for SOAP::Lite transport classes (see SOAP::Lite::Transport for details, SOAP::WSDL::Transport::HTTP for an example).</p>
<p>To provide this interface, transport modules must implement the following methods:</p>
<ul> <li>new</li> <li>send_receive <p>Dispatches a request and returns the content of the response.</p> </li> <li>code <p>Returns the status code of the last send_receive call (if any).</p> </li> <li>message <p>Returns the status message of the last send_receive call (if any).</p> </li> <li>status <p>Returns the status of the last send_receive call (if any).</p> </li> <li>is_success <p>Returns true after a send_receive was successful, false if it was not.</p> </li>
</ul>
<p>SOAP::Lite requires transport modules to pack client and server classes in one file, and to follow this naming scheme:</p>

<pre> Module name:
   &quot;SOAP::Transport::&quot; . uc($scheme)
 Client class (additional package in module):
   &quot;SOAP::Transport::&quot; . uc($scheme) . &quot;::Client&quot;
 Server class (additional package in module):
   &quot;SOAP::Transport::&quot; . uc($scheme) . &quot;::Client&quot;
</pre>
<p>SOAP::WSDL does not require you to follow these restrictions.</p>
<p>There is only one restriction in SOAP::WSDL:</p>
<p>You may only use transport classes whose name is either the module name or the module name with '::Client' appended.</p>
<p>SOAP::WSDL will try to instantiate an object of your transport class with '::Client' appended to allow using transport classes written for SOAP::Lite.</p>
<p>This may lead to errors when a different module with the name of your transport module suffixed with ::Client is also loaded.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter. All rights reserved.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: Transport.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Factory/Transport.pm $
</pre>
