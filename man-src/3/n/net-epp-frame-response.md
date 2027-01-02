---
title: "Net::EPP::Frame::Response(3)"
name: "net-epp-frame-response"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-response/"
description: "Net::EPP::Frame::Response – an instance of Net::EPP::Frame for server responses"
---

<p>Net::EPP::Frame::Response – an instance of Net::EPP::Frame for server responses</p> <h2>DESCRIPTION</h2>
<p>This module is a subclass of Net::EPP::Frame that represents EPP server responses.</p>
<p>Responses are sent back to clients when the server receives a &quot;&lt;command&gt;&quot; frame.</p> <h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Response&gt;
</pre> <h2>METHODS</h2>
<pre>        my $node = $frame-&gt;response;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;command&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;result;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;result&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;resData;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;resData&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;trID;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;trID&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;clTRID;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;clTRID&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;svTRID;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;svTRID&gt;&quot; element.</p>

<pre>        my $msg = $frame-&gt;code;
</pre>
<p>This method returns the code attribute of the &quot;&lt;result&gt;&quot; element.</p>

<pre>        my $msg = $frame-&gt;msg;
</pre>
<p>This method returns a string containing the text content of the &quot;&lt;msg&gt;&quot; element.</p>
