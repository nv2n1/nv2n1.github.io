---
title: "Net::EPP::Frame::Command::Renew::Domain(3)"
name: "net-epp-frame-command-renew-domain"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-renew-domain/"
description: "Net::EPP::Frame::Command::Renew::Domain – an instance of Net::EPP::Frame::Command::Renew for domain objects."
---

<p>Net::EPP::Frame::Command::Renew::Domain – an instance of Net::EPP::Frame::Command::Renew for domain objects.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame::Command::Renew::Domain;
        use strict;
        my $info = Net::EPP::Frame::Command::Renew::Domain-&gt;new;
        $info-&gt;setDomain('example.tld');
        print $info-&gt;toString(1);</code></pre><p>This results in an XML document like this:</p><pre><code>        &lt;?xml version="1.0" encoding="UTF-8"?&gt;
        &lt;epp xmlns="urn:ietf:params:xml:ns:epp-1.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="urn:ietf:params:xml:ns:epp-1.0
          epp-1.0.xsd"&gt;
            &lt;command&gt;
              &lt;renew&gt;
                &lt;domain:renew
                  xmlns:domain="urn:ietf:params:xml:ns:domain-1.0"
                  xsi:schemaLocation="urn:ietf:params:xml:ns:domain-1.0
                  domain-1.0.xsd"&gt;
                    &lt;domain:name&gt;example.tldE&lt;lt&gt;/domain:name&gt;
                &lt;/domain:renew&gt;
              &lt;/renew&gt;
              &lt;clTRID&gt;0cf1b8f7e14547d26f03b7641660c641d9e79f45&lt;/clTRIDE&lt;gt&gt;
            &lt;/command&gt;
        &lt;/epp&gt;</code></pre><h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Renew&gt;
                    +----L&lt;Net::EPP::Frame::Command::Renew::Domain&gt;
</pre> <h2>METHODS</h2>
<pre>        $frame-&gt;setDomain('example.tld');
</pre>
<p>This method specifies the domain name for the renew.</p>

<pre>        $frame-&gt;period($years);
</pre>
<p>This sets the optional renewal period.</p>

<pre>        $frame-&gt;setCurExpDate($date)
</pre>
<p>This sets the current expiry date for the domain.</p>
