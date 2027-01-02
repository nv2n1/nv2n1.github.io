---
title: "Net::EPP::Frame::Command::Update(3)"
name: "net-epp-frame-command-update"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-update/"
description: "Net::EPP::Frame::Command::Update – an instance of Net::EPP::Frame::Command for the EPP \"<update>\" command."
---

<p>Net::EPP::Frame::Command::Update – an instance of Net::EPP::Frame::Command for the EPP &quot;&lt;update&gt;&quot; command.</p> <h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Update&gt;
</pre> <h2>METHODS</h2>
<pre>        my $el = $frame-&gt;add;
        my $el = $frame-&gt;rem;
        my $el = $frame-&gt;chg;
</pre>
<p>These methods return the elements that should be used to contain the changes to be made to the object (ie &quot;domain:add&quot;, &quot;domain:rem&quot;, &quot;domain:chg&quot;).</p>
