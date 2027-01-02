---
title: "Net::EPP::Frame::Command::Create::Domain(3)"
name: "net-epp-frame-command-create-domain"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-create-domain/"
description: "Net::EPP::Frame::Command::Create::Domain – an instance of Net::EPP::Frame::Command::Create for domain objects."
---

<p>Net::EPP::Frame::Command::Create::Domain – an instance of Net::EPP::Frame::Command::Create for domain objects.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame::Command::Create::Domain;
        use strict;
        my $create = Net::EPP::Frame::Command::Create::Domain-&gt;new;
        $create-&gt;setDomain('example.uk.com);
        print $create-&gt;toString(1);</code></pre><p>This results in an XML document like this:</p><pre><code>        &lt;?xml version="1.0" encoding="UTF-8"?&gt;
        &lt;epp xmlns="urn:ietf:params:xml:ns:epp-1.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="urn:ietf:params:xml:ns:epp-1.0
          epp-1.0.xsd"&gt;
            &lt;command&gt;
              &lt;check&gt;
                &lt;domain:create
                  xmlns:contact="urn:ietf:params:xml:ns:contact-1.0"
                  xsi:schemaLocation="urn:ietf:params:xml:ns:contact-1.0
                  contact-1.0.xsd"&gt;
                    &lt;domain:name&gt;example-1.tldE&lt;lt&gt;/domain:name&gt;
                &lt;/domain:create&gt;
              &lt;/check&gt;
              &lt;clTRID&gt;0cf1b8f7e14547d26f03b7641660c641d9e79f45&lt;/clTRIDE&lt;gt&gt;
            &lt;/command&gt;
        &lt;/epp&gt;</code></pre><h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Create&gt;
                    +----L&lt;Net::EPP::Frame::Command::Create::Domain&gt;
</pre> <h2>METHODS</h2>
<pre>        my $element = $frame-&gt;setDomain($domain_name);
</pre>
<p>This sets the name of the object to be created. Returns the &quot;&lt;domain:name&gt;&quot; element.</p> <h2></h2>
<pre>        $frame-&gt;setPeriod(1, 'y');
</pre>
<p>Set the initial registration period. The second argument is optional.</p> <h2></h2>
<pre>        $frame-&gt;setRegistrant($id);
</pre>
<p>Set the registrant.</p> <h2></h2>
<pre>        $frame-&gt;setContacts({
                'admin'   =&gt; 'H12345',
                'tech'    =&gt; 'H54321',
                'billing' =&gt; 'H23451',
        }));
</pre>
<p>Set the contacts.</p> <h3>TTL Extension</h3>
<pre>    $frame-&gt;setTTLs({
        NS =&gt; 3600,
        DS =&gt; 900,
    });
</pre>
<p>Specify TTLs for DNS records above the zone cut. The server must support the TTL extension.</p>
