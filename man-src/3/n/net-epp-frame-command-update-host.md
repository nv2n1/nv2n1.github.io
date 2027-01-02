---
title: "Net::EPP::Frame::Command::Update::Host(3)"
name: "net-epp-frame-command-update-host"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-update-host/"
description: "Net::EPP::Frame::Command::Update::Host – an instance of Net::EPP::Frame::Command::Update for host objects."
---

<p>Net::EPP::Frame::Command::Update::Host – an instance of Net::EPP::Frame::Command::Update for host objects.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame::Command::Update::Host;
        use strict;
        my $info = Net::EPP::Frame::Command::Update::Host-&gt;new;
        $info-&gt;setHost('ns0.example.tld');
        print $info-&gt;toString(1);</code></pre><p>This results in an XML document like this:</p><pre><code>        &lt;?xml version="1.0" encoding="UTF-8"?&gt;
        &lt;epp xmlns="urn:ietf:params:xml:ns:epp-1.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="urn:ietf:params:xml:ns:epp-1.0
          epp-1.0.xsd"&gt;
            &lt;command&gt;
              &lt;info&gt;
                &lt;host:update
                  xmlns:host="urn:ietf:params:xml:ns:host-1.0"
                  xsi:schemaLocation="urn:ietf:params:xml:ns:host-1.0
                  host-1.0.xsd"&gt;
                    &lt;host:name&gt;example-1.tldE&lt;lt&gt;/host:name&gt;
                &lt;/host:update&gt;
              &lt;/info&gt;
              &lt;clTRID&gt;0cf1b8f7e14547d26f03b7641660c641d9e79f45&lt;/clTRIDE&lt;gt&gt;
            &lt;/command&gt;
        &lt;/epp&gt;</code></pre><h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Update&gt;
                    +----L&lt;Net::EPP::Frame::Command::Update::Host&gt;
</pre> <h2>METHODS</h2>
<pre>        $frame-&gt;setHost($host_name);
</pre>
<p>This specifies the host object to be updated.</p>

<pre>        $frame-&gt;addStatus($type, $info);
</pre>
<p>Add a status of $type with the optional extra $info.</p>

<pre>        $frame-&gt;remStatus($type);
</pre>
<p>Remove a status of $type.</p>

<pre>        $frame-&gt;addAddr({ 'ip' =&gt; '10.0.0.1', 'version' =&gt; 'v4' });
</pre>
<p>Add a set of IP addresses to the host object. EPP supports multiple addresses of different versions.</p>

<pre>        $frame-&gt;remAddr({ 'ip' =&gt; '10.0.0.2', 'version' =&gt; 'v4' });
</pre>
<p>Remove a set of IP addresses from the host object. EPP supports multiple addresses of different versions.</p>

<pre>        my $el = $frame-&gt;chg;
</pre>
<p>Lazy-building of 'host:chg'element.</p>

<pre>        $frame-&gt;chgName('ns2.example.com');
</pre>
<p>Change a name of host.</p> <h3>TTL Extension</h3>
<pre>    $frame-&gt;chgTTLs({
        A =&gt; 3600,
        AAAA =&gt; 900,
    });
</pre>
<p>Specify TTLs for glue records. The server must support the TTL extension.</p>
