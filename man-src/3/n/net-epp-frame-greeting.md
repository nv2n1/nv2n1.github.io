---
title: "Net::EPP::Frame::Greeting(3)"
name: "net-epp-frame-greeting"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-greeting/"
description: "Net::EPP::Frame::Greeting – an instance of Net::EPP::Frame for server greetings"
---

<p>Net::EPP::Frame::Greeting – an instance of Net::EPP::Frame for server greetings</p> <h2>DESCRIPTION</h2>
<p>This module is a subclass of Net::EPP::Frame that represents EPP server greetings.</p>
<p>According to the EPP RFC, the server must transmit an EPP greeting frame to the client upon connection, and in response to an EPP &quot;&lt;hello&gt;&quot; command. The &quot;&lt;greeting&gt;&quot; frame provides information about the server, including the server time, access control rules, and a list of the object types that are provisioned by the server.</p> <h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Greeting&gt;
</pre> <h2>METHODS</h2>
<pre>        my $node = $frame-&gt;greeting;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;greeting&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;svID;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;svID&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;svDate;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;svDate&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;svcMenu;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;svcMenu&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;dcp;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;dcp&gt;&quot; element.</p>
