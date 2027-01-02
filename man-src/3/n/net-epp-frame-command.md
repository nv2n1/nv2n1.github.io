---
title: "Net::EPP::Frame::Command(3)"
name: "net-epp-frame-command"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command/"
description: "Net::EPP::Frame::Command – an instance of Net::EPP::Frame for client commands"
---

<p>Net::EPP::Frame::Command – an instance of Net::EPP::Frame for client commands</p> <h2>DESCRIPTION</h2>
<p>This module is a base class for the Net::EPP::Frame::* subclasses, you should never need to access it directly.</p> <h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
</pre> <h2>METHODS</h2>
<pre>        my $object = $frame-&gt;addObject(@spec);
</pre>
<p>This method creates and returns a new element corresponding to the data in @spec, and appends it to the &quot;command&quot; element (as returned by the getCommandType() method below).</p>
<p>The Net::EPP::Frame::ObjectSpec module can be used to quickly retrieve EPP object specifications.</p>

<pre>        my $type = $frame-&gt;getCommandType;
</pre>
<p>This method returns a scalar containing the command type (eg 'create').</p>

<pre>        my $type = $frame-&gt;getCommandNode;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the command in question, eg the &quot;&lt;create&gt;&quot; element (for a Net::EPP::Frame::Command::Create object). It is within this element that EPP objects are placed.</p>

<pre>        my $node = $frame-&gt;command;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;command&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;clTRID;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;clTRID&gt;&quot; element.</p>

<pre>    my $extension = $frame-&gt;extension;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;extension&gt;&quot; element. If one does not exist, it will be created and inserted at the correct position.</p>

<pre>    my $element = $frame-&gt;createExtensionElementFor($xmlns);
</pre>
<p>This methods creates a new element in the &quot;&lt;extension&gt;&quot; element for the EPP extension specified by $xmlns which can be obtained from Net::EPP::Frame::ObjectSpec. The element's tag name will correspond to the command name (&quot;create&quot;, &quot;update&quot; etc).</p>

<pre>    Example usage:
    my $frame = Net::EPP::Frame::Command::Info::Domain-&gt;new;
    my $element = $frame-&gt;createExtensionElementFor(
        Net::EPP::Frame::ObjectSpec-&gt;xmlns('foobar')
    );
    // prints &lt;info xmlns=&quot;namespace:for:foobar&quot;/&gt;
    print $element-&gt;toString();
</pre>
