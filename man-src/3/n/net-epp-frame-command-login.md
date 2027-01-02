---
title: "Net::EPP::Frame::Command::Login(3)"
name: "net-epp-frame-command-login"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-login/"
description: "Net::EPP::Frame::Command::Login – an instance of Net::EPP::Frame::Command for the EPP \"<login>\" command."
---

<p>Net::EPP::Frame::Command::Login – an instance of Net::EPP::Frame::Command for the EPP &quot;&lt;login&gt;&quot; command.</p> <h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Login&gt;
</pre> <h2>METHODS</h2>
<pre>        my $node = $frame-&gt;clID;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;clID&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;pw;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;pw&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;newPW;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;newPW&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;svcs;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;svcs&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;options;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;options&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;version;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;version&gt;&quot; element.</p>

<pre>        my $node = $frame-&gt;lang;
</pre>
<p>This method returns the XML::LibXML::Element object corresponding to the &quot;&lt;lang&gt;&quot; element.</p>
