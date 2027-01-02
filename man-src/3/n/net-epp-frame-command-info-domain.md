---
title: "Net::EPP::Frame::Command::Info::Domain(3)"
name: "net-epp-frame-command-info-domain"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-info-domain/"
description: "Net::EPP::Frame::Command::Info::Domain – an instance of Net::EPP::Frame::Command::Info for domain names."
---

<p>Net::EPP::Frame::Command::Info::Domain – an instance of Net::EPP::Frame::Command::Info for domain names.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame::Command::Info::Domain;
        use strict;
        my $info = Net::EPP::Frame::Command::Info::Domain-&gt;new;
        $info-&gt;setDomain('example.tld');
        print $info-&gt;toString(1);</code></pre><p>This results in an XML document like this:</p><pre><code>        &lt;?xml version="1.0" encoding="UTF-8"?&gt;
        &lt;epp xmlns="urn:ietf:params:xml:ns:epp-1.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="urn:ietf:params:xml:ns:epp-1.0
          epp-1.0.xsd"&gt;
            &lt;command&gt;
              &lt;info&gt;
                &lt;domain:info
                  xmlns:domain="urn:ietf:params:xml:ns:domain-1.0"
                  xsi:schemaLocation="urn:ietf:params:xml:ns:domain-1.0
                  domain-1.0.xsd"&gt;
                    &lt;domain:name&gt;example-1.tldE&lt;lt&gt;/domain:name&gt;
                &lt;/domain:info&gt;
              &lt;/info&gt;
              &lt;clTRID&gt;0cf1b8f7e14547d26f03b7641660c641d9e79f45&lt;/clTRIDE&lt;gt&gt;
            &lt;/command&gt;
        &lt;/epp&gt;</code></pre><h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Info&gt;
                    +----L&lt;Net::EPP::Frame::Command::Info::Domain&gt;
</pre> <h2>METHODS</h2>
<pre>        $frame-&gt;setDomain($domain_name, $hosts);
</pre>
<p>This specifies the domain name for which information is being requested. The $hosts argument is the content of the &quot;hosts&quot; attribute (set to &quot;all&quot; by default).</p>
