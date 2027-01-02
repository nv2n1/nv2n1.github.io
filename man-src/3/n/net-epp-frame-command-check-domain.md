---
title: "Net::EPP::Frame::Command::Check::Domain(3)"
name: "net-epp-frame-command-check-domain"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-check-domain/"
description: "Net::EPP::Frame::Command::Check::Domain – an instance of Net::EPP::Frame::Command::Check for domain names."
---

<p>Net::EPP::Frame::Command::Check::Domain – an instance of Net::EPP::Frame::Command::Check for domain names.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame::Command::Check::Domain;
        use strict;
        my $check = Net::EPP::Frame::Command::Check::Domain-&gt;new;
        $check-&gt;addDomain('example-1.tld');
        $check-&gt;addDomain('example-2.tld');
        $check-&gt;addDomain('example-2.tld');
        print $check-&gt;toString(1);</code></pre><p>This results in an XML document like this:</p><pre><code>        &lt;?xml version="1.0" encoding="UTF-8"?&gt;
        &lt;epp xmlns="urn:ietf:params:xml:ns:epp-1.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="urn:ietf:params:xml:ns:epp-1.0
          epp-1.0.xsd"&gt;
            &lt;command&gt;
              &lt;check&gt;
                &lt;domain:check
                  xmlns:domain="urn:ietf:params:xml:ns:domain-1.0"
                  xsi:schemaLocation="urn:ietf:params:xml:ns:domain-1.0
                  domain-1.0.xsd"&gt;
                    &lt;domain:name&gt;example-1.tldE&lt;lt&gt;/domain:name&gt;
                    &lt;domain:name&gt;example-2.tldE&lt;lt&gt;/domain:name&gt;
                    &lt;domain:name&gt;example-3.tldE&lt;lt&gt;/domain:name&gt;
                &lt;/domain:check&gt;
              &lt;/check&gt;
              &lt;clTRID&gt;0cf1b8f7e14547d26f03b7641660c641d9e79f45&lt;/clTRIDE&lt;gt&gt;
            &lt;/command&gt;
        &lt;/epp&gt;</code></pre><h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Check&gt;
                    +----L&lt;Net::EPP::Frame::Command::Check::Domain&gt;
</pre> <h2>METHODS</h2>
<pre>        $frame-&gt;addDomain($domain_name);
</pre>
<p>This adds a domain name to the list of domains to be checked.</p>
