---
title: "Net::EPP::Frame::Command::Update::Domain(3)"
name: "net-epp-frame-command-update-domain"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-update-domain/"
description: "Net::EPP::Frame::Command::Update::Domain – an instance of Net::EPP::Frame::Command::Update for domain names."
---

<p>Net::EPP::Frame::Command::Update::Domain – an instance of Net::EPP::Frame::Command::Update for domain names.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame::Command::Update::Domain;
        use strict;
        my $info = Net::EPP::Frame::Command::Update::Domain-&gt;new;
        $info-&gt;setDomain('example.tld');
        print $info-&gt;toString(1);</code></pre><p>This results in an XML document like this:</p><pre><code>        &lt;?xml version="1.0" encoding="UTF-8"?&gt;
        &lt;epp xmlns="urn:ietf:params:xml:ns:epp-1.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="urn:ietf:params:xml:ns:epp-1.0
          epp-1.0.xsd"&gt;
            &lt;command&gt;
              &lt;update&gt;
                &lt;domain:update
                  xmlns:domain="urn:ietf:params:xml:ns:domain-1.0"
                  xsi:schemaLocation="urn:ietf:params:xml:ns:domain-1.0
                  domain-1.0.xsd"&gt;
                    &lt;domain:name&gt;example-1.tldE&lt;lt&gt;/domain:name&gt;
                &lt;/domain:update&gt;
              &lt;/update&gt;
              &lt;clTRID&gt;0cf1b8f7e14547d26f03b7641660c641d9e79f45&lt;/clTRIDE&lt;gt&gt;
            &lt;/command&gt;
        &lt;/epp&gt;</code></pre><h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Update&gt;
                    +----L&lt;Net::EPP::Frame::Command::Update::Domain&gt;
</pre> <h2>METHODS</h2>
<pre>        $frame-&gt;setDomain($domain_name);
</pre>
<p>This specifies the domain name to be updated.</p>

<pre>        $frame-&gt;addStatus($type, $info);
</pre>
<p>Add a status of $type with the optional extra $info.</p>

<pre>        $frame-&gt;remStatus($type);
</pre>
<p>Remove a status of $type.</p>

<pre>        $frame-&gt;addContact($type, $contact);
</pre>
<p>Add a contact of $type.</p>

<pre>        $frame-&gt;remContact($type, $contact);
</pre>
<p>Remove a contact of $type.</p>

<pre>        $frame-&gt;chgAuthinfo($auth);
</pre>
<p>Change the authinfo.</p>

<pre>        $frame-&gt;chgRegistrant($registrant);
</pre>
<p>Change the authinfo.</p>

<pre>        $frame-&gt;addNS('ns0.example.com'); # host object mode
        $frame-&gt;addNS({'name' =&gt; 'ns0.example.com', 'addrs' =&gt; [ { 'addr' =&gt; '127.0.0.1', 'type' =&gt; 4 } ] }); # host attribute mode
</pre>

<pre>        $frame-&gt;remNS('ns0.example.com'); # host object mode
        $frame-&gt;remNS({'name' =&gt; 'ns0.example.com', 'addrs' =&gt; [ { 'addr' =&gt; '127.0.0.1', 'type' =&gt; 4 } ] }); # host attribute mode
</pre> <h3>DNSSEC methods</h3> <h3>TTL Extension</h3>
<pre>    $frame-&gt;chgTTLs({
        NS =&gt; 3600,
        DS =&gt; 900,
    });
</pre>
<p>Specify TTLs for DNS records above the zone cut. The server must support the TTL extension.</p>
