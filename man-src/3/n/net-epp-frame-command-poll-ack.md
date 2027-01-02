---
title: "Net::EPP::Frame::Command::Poll::Ack(3)"
name: "net-epp-frame-command-poll-ack"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-poll-ack/"
description: "Net::EPP::Frame::Command::Poll::Ack – an instance of Net::EPP::Frame::Command for the EPP \"<Poll>\" acknowledge command."
---

<p>Net::EPP::Frame::Command::Poll::Ack – an instance of Net::EPP::Frame::Command for the EPP &quot;&lt;Poll&gt;&quot; acknowledge command.</p> <h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Poll&gt;
</pre> <h2>METHODS</h2>
<pre>        $frame-&gt;setMsgID($id);
</pre>
<p>This method sets the &quot;msgID&quot; attribute on the &quot;&lt;poll&gt;&quot; element that is used to specify the message ID being acknowleged.</p>
