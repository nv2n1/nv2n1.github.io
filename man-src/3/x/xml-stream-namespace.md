---
title: "XML::Stream::Namespace(3)"
name: "xml-stream-namespace"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-stream-namespace/"
description: "XML::Stream::Namespace – Object to make defining Namespaces easier in XML::Stream."
---

<p>XML::Stream::Namespace – Object to make defining Namespaces easier in <br/> XML::Stream.</p> <h2>SYNOPSIS</h2>
<p>XML::Stream::Namespace is a helper package to XML::Stream. It provides a clean way of defining Namespaces for XML::Stream to use when connecting.</p><h2>DESCRIPTION</h2>
<pre>  This module allows you to set and read elements from an XML::Stream
  Namespace.
</pre> <h2>METHODS</h2>
<pre>  SetNamespace(&quot;mynamespace&quot;);
  SetXMLNS(&quot;http://www.mynamespace.com/xmlns&quot;);
  SetAttributes(attrib1=&gt;&quot;value1&quot;,
                attrib2=&gt;&quot;value2&quot;);
  GetNamespace() returns &quot;mynamespace&quot;
  GetXMLNS() returns &quot;http://www.mynamespace.com/xmlns&quot;
  GetAttributes() returns a hash ( attrib1=&gt;&quot;value1&quot;,attrib2=&gt;&quot;value2&quot;)
  GetStream() returns the following string:
    &quot;xmlns:mynamespace='http://www.nynamespace.com/xmlns' 
     mynamespace:attrib1='value1' 
     mynamespace:attrib2='value2'&quot;
</pre> <h2>EXAMPLES</h2>
<pre>  $myNamespace = XML::Stream::Namespace-&gt;new(&quot;mynamspace&quot;);
  $myNamespace-&gt;SetXMLNS(&quot;http://www.mynamespace.org/xmlns&quot;);
  $myNamespace-&gt;SetAttributes(foo=&gt;&quot;bar&quot;,
                              bob=&gt;&quot;vila&quot;);
  $stream = XML::Stream-&gt;new;
  $stream-&gt;Connect(name=&gt;&quot;foo.bar.org&quot;,
                   port=&gt;1234,
                   namespace=&gt;&quot;foo:bar&quot;,
                   namespaces=&gt;[ $myNamespace ]);
  #
  # The above Connect will send the following as the opening string
  # of the stream to foo.bar.org:1234...
  #
  #   &lt;stream:stream 
  #    xmlns:stream=&quot;http://etherx.jabber.org/streams&quot;
  #    to=&quot;foo.bar.org&quot;
  #    xmlns=&quot;foo:bar&quot; 
  #    xmlns:mynamespace=&quot;http://www.mynamespace.org/xmlns&quot;
  #    mynamespace:foo=&quot;bar&quot;
  #    mynamespace:bob=&quot;vila&quot;&gt;
  #
</pre> <h2>AUTHOR</h2>
<p>Written by Ryan Eatmon in February 2000 Idea By Thomas Charron in January of 2000 for http://etherx.jabber.org/streams/</p>
<p>Currently maintained by Darian Anthony Patrick.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2004 Jabber Software Foundation http://jabber.org/</p>
<p>This module licensed under the LGPL, version 2.1.</p>
