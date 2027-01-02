---
title: "Net::EPP::Frame::Hello(3)"
name: "net-epp-frame-hello"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-hello/"
description: "Net::EPP::Frame::Hello – an instance of Net::EPP::Frame for client greetings"
---

<p>Net::EPP::Frame::Hello – an instance of Net::EPP::Frame for client greetings</p> <h2>DESCRIPTION</h2>
<p>This module is a subclass of Net::EPP::Frame that represents EPP client greetings.</p>
<p>Clients can send a greeting to an EPP server at any time during a session. According to the EPP RFC, the server must transmit an EPP greeting frame to the client upon connection, and in response to an EPP &quot;&lt;hello&gt;&quot; command. The &quot;&lt;greeting&gt;&quot; frame provides information about the server, including the server time, access control rules, and a list of the object types that are provisioned by the server.</p> <h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Hello&gt;
</pre> <h2>METHODS</h2>
<p>This module does not define any methods in addition to those it inherits from its ancestors.</p>
