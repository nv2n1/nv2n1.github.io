---
title: "Net::XMPP(3)"
name: "net-xmpp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xmpp/"
description: "Net::XMPP – XMPP Perl Library"
---

<p>Net::XMPP – XMPP Perl Library</p> <h2>SYNOPSIS</h2>
<p>Net::XMPP provides a Perl user with access to the Extensible Messaging and Presence Protocol (XMPP).</p><p>For more information about XMPP visit:</p><p>&lt;http://www.xmpp.org&gt;</p><h2>DESCRIPTION</h2>
<p>Net::XMPP is a convenient tool to use for any perl script that would like to utilize the XMPP Instant Messaging protocol. While not a client in and of itself, it provides all of the necessary back-end functions to make a CGI client or command-line perl client feasible and easy to use. Net::XMPP is a wrapper around the rest of the official Net::XMPP::xxxxxx packages.</p>
<p>There is are example scripts in the example directory that provide you with examples of very simple XMPP programs.</p>
<p>NOTE: The parser that XML::Stream::Parser provides, as are most Perl parsers, is synchronous. If you are in the middle of parsing a packet and call a user defined callback, the Parser is blocked until your callback finishes. This means you cannot be operating on a packet, send out another packet and wait for a response to that packet. It will never get to you. Threading might solve this, but as of this writing threading in Perl is not quite up to par yet. This issue will be revisted in the future.</p> <h2>EXAMPLES</h2>
<pre>  use Net::XMPP;
  my $client = Net::XMPP::Client-&gt;new();
</pre> <h2>METHODS</h2>
<p>The Net::XMPP module does not define any methods that you will call directly in your code. Instead you will instantiate objects that call functions from this module to do work. The three main objects that you will work with are the Message, Presence, and IQ modules. Each one corresponds to the Jabber equivalent and allows you get and set all parts of those packets.</p>
<p>There are a few functions that are the same across all of the objects:</p> <h3>Retrieval functions</h3>
<dl> 
<dt>GetXML</dt> 
<dd>Returns the XML string that represents the data contained in the object.  <pre>  $xml  = $obj-&gt;GetXML();
    </pre> </dd> 
<dt>GetChild</dt> 
<dd>Returns an array of Net::XMPP::Stanza objects that represent all of the stanzas in the object that are namespaced. If you specify a namespace then only stanza objects with that XMLNS are returned.  <pre>  @xObj = $obj-&gt;GetChild();
  @xObj = $obj-&gt;GetChild(&quot;my:namespace&quot;);
    </pre> </dd> 
<dt>GetTag</dt> 
<dd>Return the root tag name of the packet.</dd> 
<dt>GetTree</dt> 
<dd>Return the XML::Stream::Node object that contains the data. See XML::Stream::Node for methods you can call on this object.</dd>
</dl> <h3>Creation functions</h3>
<dl> 
<dt>NewChild</dt> 
<dd> <pre>  NewChild(namespace)
  NewChild(namespace,tag)
    </pre> <p>Creates a new Net::XMPP::Stanza object with the specified namespace and root tag of whatever the namespace says its root tag should be. Optionally you may specify another root tag if the default is not desired, or the namespace requres you to set one.</p>  <pre>  $xObj = $obj-&gt;NewChild(&quot;my:namespace&quot;);
  $xObj = $obj-&gt;NewChild(&quot;my:namespace&quot;,&quot;foo&quot;);
    </pre> <p>ie. &lt;foo xmlns='my:namespace'...&gt;&lt;/foo&gt;</p> </dd> 
<dt>InsertRawXML</dt> 
<dd> <pre>  InsertRawXML(string)
    </pre> <p>puts the specified string raw into the XML packet that you call this on.</p>  <pre>  $message-&gt;InsertRawXML(&quot;&lt;foo&gt;&lt;/foo&gt;&quot;)
    &lt;message...&gt;...&lt;foo&gt;&lt;/foo&gt;&lt;/message&gt;
  $x = $message-&gt;NewChild(..);
  $x-&gt;InsertRawXML(&quot;test&quot;);
  $query = $iq-&gt;GetChild(..);
  $query-&gt;InsertRawXML(&quot;test&quot;);
    </pre> </dd> 
<dt>ClearRawXML</dt> 
<dd> <pre>  ClearRawXML()
    </pre> <p>Removes the raw XML from the packet.</p> </dd>
</dl> <h3>Removal functions</h3>
<dl> 
<dt>RemoveChild</dt> 
<dd> <pre>  RemoveChild()
  RemoveChild(namespace)
    </pre> <p>Removes all of the namespaces child elements from the object. If a namespace is provided, then only the children with that namespace are removed.</p> </dd>
</dl> <h3>Test functions</h3>
<dl> 
<dt>DefinedChild</dt> 
<dd> <pre>  DefinedChild()
  DefinedChild(namespace)
    </pre> <p>Returns 1 if there are any known namespaced stanzas in the packet, 0 otherwise. Optionally you can specify a namespace and determine if there are any stanzas with that namespace.</p>  <pre>  $test = $obj-&gt;DefinedChild();
  $test = $obj-&gt;DefinedChild(&quot;my:namespace&quot;);
    </pre> </dd>
</dl> <h2>PACKAGES</h2>
<p>For more information on each of these packages, please see the man page for each one.</p> <h3>Net::XMPP::Client</h3>
<p>This package contains the code needed to communicate with an XMPP server: login, wait for messages, send messages, and logout. It uses XML::Stream to read the stream from the server and based on what kind of tag it encounters it calls a function to handle the tag.</p> <h3>Net::XMPP::Protocol</h3>
<p>A collection of high-level functions that Client uses to make their lives easier. These methods are inherited by the Client.</p> <h3>Net::XMPP::JID</h3>
<p>The XMPP IDs consist of three parts: user id, server, and resource. This module gives you access to those components without having to parse the string yourself.</p> <h3>Net::XMPP::Message</h3>
<p>Everything needed to create and read a &lt;message/&gt; received from the server.</p> <h3>Net::XMPP::Presence</h3>
<p>Everything needed to create and read a &lt;presence/&gt; received from the server.</p> <h3>Net::XMPP::IQ</h3>
<p>IQ is a wrapper around a number of modules that provide support for the various Info/Query namespaces that XMPP recognizes.</p> <h3>Net::XMPP::Stanza</h3>
<p>This module represents a namespaced stanza that is used to extend a &lt;message/&gt;, &lt;presence/&gt;, and &lt;iq/&gt;.</p>
<p>The man page for Net::XMPP::Stanza contains a listing of all supported namespaces, and the methods that are supported by the objects that represent those namespaces.</p> <h3>Net::XMPP::Namespaces</h3>
<p>XMPP allows for any stanza to be extended by any bit of XML. This module contains all of the internals for defining the XMPP based extensions defined by the IETF. The documentation for this module explains more about how to add your own custom namespace and have it be supported.</p> <h2>AUTHOR</h2>
<p>Originally authored by Ryan Eatmon.</p>
<p>Previously maintained by Eric Hacker.</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>BUGS</h2>
<p>See unpatched issues at &lt;https://rt.cpan.org/Dist/Display.html?Queue=Net-XMPP&gt;.</p>
<p>There is at least one issue with XML::Stream providing different node structures depending on how the node is created. Net::XMPP should now be able to handle this, but who knows what else lurks.</p> <h2>COPYRIGHT</h2>
<p>This module is free software, you can redistribute it and/or modify it under the LGPL 2.1.</p>
