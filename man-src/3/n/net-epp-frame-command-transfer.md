---
title: "Net::EPP::Frame::Command::Transfer(3)"
name: "net-epp-frame-command-transfer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-transfer/"
description: "Net::EPP::Frame::Command::Transfer – an instance of Net::EPP::Frame::Command for the EPP \"<transfer>\" command."
---

<p>Net::EPP::Frame::Command::Transfer – an instance of Net::EPP::Frame::Command for the EPP &quot;&lt;transfer&gt;&quot; command.</p> <h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Transfer&gt;
</pre> <h2>METHODS</h2>
<pre>        $frame-&gt;setOp($op);
</pre>
<p>Sets the op of the frame (i.e. &quot;request&quot;, &quot;cancel&quot;, &quot;approve&quot; or &quot;reject&quot;).</p>
