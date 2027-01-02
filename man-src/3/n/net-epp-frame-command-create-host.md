---
title: "Net::EPP::Frame::Command::Create::Host(3)"
name: "net-epp-frame-command-create-host"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-create-host/"
description: "Net::EPP::Frame::Command::Create::Host – an instance of Net::EPP::Frame::Command::Create for host objects."
---

<p>Net::EPP::Frame::Command::Create::Host – an instance of Net::EPP::Frame::Command::Create for host objects.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame::Command::Create::Host;
        use strict;
        my $create = Net::EPP::Frame::Command::Create::Host-&gt;new;
        $create-&gt;setHost('ns1.example.uk.com);
        print $create-&gt;toString(1);</code></pre><p>This results in an XML document like this:</p><pre><code>        &lt;?xml version="1.0" encoding="UTF-8"?&gt;
        &lt;epp xmlns="urn:ietf:params:xml:ns:epp-1.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="urn:ietf:params:xml:ns:epp-1.0
          epp-1.0.xsd"&gt;
            &lt;command&gt;
              &lt;create&gt;
                &lt;host:create
                  xmlns:contact="urn:ietf:params:xml:ns:host-1.0"
                  xsi:schemaLocation="urn:ietf:params:xml:ns:host-1.0
                  host-1.0.xsd"&gt;
                    &lt;host:name&gt;ns1.example.uk.com&lt;/host:name&gt;
                &lt;/domain:create&gt;
              &lt;/create&gt;
              &lt;clTRID&gt;0cf1b8f7e14547d26f03b7641660c641d9e79f45&lt;/clTRIDE&gt;
            &lt;/command&gt;
        &lt;/epp&gt;</code></pre><h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Create&gt;
                    +----L&lt;Net::EPP::Frame::Command::Create::Host&gt;
</pre> <h2>METHODS</h2>
<pre>        my $element = $frame-&gt;setHost($host_name);
</pre>
<p>This sets the name of the object to be created. Returns the &lt;&lt;host:name&gt;&gt; element.</p>

<pre>        $frame-&gt;setAddr({ 'ip' =&gt; '10.0.0.1', 'version' =&gt; 'v4' });
</pre>
<p>This adds an IP address to the host object. EPP supports multiple addresses of different versions.</p> <h3>TTL Extension</h3>
<pre>    $frame-&gt;setTTLs({
        A =&gt; 3600,
        AAAA =&gt; 900,
    });
</pre>
<p>Specify TTLs for glue records. The server must support the TTL extension.</p>
