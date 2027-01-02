---
title: "Net::EPP::Frame(3)"
name: "net-epp-frame"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame/"
description: "Net::EPP::Frame – An EPP XML frame system built on top of XML::LibXML."
---

<p>Net::EPP::Frame – An EPP XML frame system built on top of XML::LibXML.</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/perl
        use Net::EPP::Client;
        use Net::EPP::Frame;
        use Net::EPP::ObjectSpec;
        use Digest::MD5 qw(md5_hex);
        use Time::HiRes qw(time);
        use strict;
        #
        # establish a connection to an EPP server:
        #
        my $epp = Net::EPP::Client-&gt;new(
                host    =&gt; 'epp.registry.tld',
                port    =&gt; 700,
                ssl     =&gt; 1,
                dom     =&gt; 1,
        );
        my $greeting = $epp-&gt;connect;
        #
        # log in:
        #
        my $login = Net::EPP::Frame::Command::Login-&gt;new;
        $login-&gt;clID-&gt;appendText($userid);
        $login-&gt;pw-&gt;appendText($passwd);
        #
        # set the client transaction ID:
        #
        $login-&gt;clTRID-&gt;appendText(md5_hex(Time::HiRes::time().$$));
        #
        # check the response from the log in:
        #
        my $answer = $epp-&gt;request($login);
        my $result = ($answer-&gt;getElementsByTagName('result'))[0];
        if ($result-&gt;getAttribute('code') != 1000) {
                die("Login failed!");
        }
        #
        # OK, let's do a domain name check:
        #
        my $check = Net::EPP::Frame::Command::Check-&gt;new;
        #
        # get the spec from L&lt;Net::EPP::Frame::ObjectSpec&gt;:
        #
        my @spec = Net::EPP::Frame::ObjectSpec-&gt;spec('domain');
        #
        # create a domain object using the spec:
        #
        my $domain = $check-&gt;addObject(@spec);
        #
        # set the domain name we want to check:
        #
        my $name = $check-&gt;createElement('domain:name');
        $name-&gt;appendText('example.tld');
        #
        # set the client transaction ID:
        #
        $check-&gt;clTRID-&gt;appendText(md5_hex(time().$$));
        #
        # assemble the frame:
        #
        $domain-&gt;addChild($name);
        #
        # send the request:
        #
        my $answer = $epp-&gt;request($check);
        # and so on...</code></pre><h2>DESCRIPTION</h2>
<p>The Extensible Provisioning Protocol (EPP) &lt;https://www.rfc-editor.org/info/std69&gt; uses XML documents called &quot;frames&quot; send data to and from clients and servers.</p>
<p>This module implements a subclass of the XML::LibXML::Document module that simplifies the process of creation of these frames. It is designed to be used alongside the Net::EPP::Client and Net::EPP::Simple modules, but could also be used on the server side.</p> <h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
</pre> <h2>USAGE</h2>
<p>As a rule, you will not need to create &quot;Net::EPP::Frame&quot; objects directly. Instead, you should use one of the subclasses included with the distribution. The subclasses all inherit from &quot;Net::EPP::Frame&quot;.</p>
<p>&quot;Net::EPP::Frame&quot; is itself a subclass of XML::LibXML::Document so all the methods available from that class are also available to instances of &quot;Net::EPP::Frame&quot;.</p>
<p>The available subclasses of &quot;Net::EPP::Frame&quot; exist to add any additional elements required by the EPP specification. For example, the &lt;login&gt; frame must contain the &lt;clID&gt; and &lt;pw&gt; frames, so when you create a new Net::EPP::Frame::Command::Login object, you get these already defined.</p>
<p>These classes also have convenience methods, so for the above example, you can call the &quot;$login-&gt;clID&quot; and &quot;$login-&gt;pw&quot; methods to get the XML::LibXML::Node objects correesponding to those elements.</p> <h3>RATIONALE</h3>
<p>You could just as easily construct your EPP frames from templates or just lots of printf() calls. But using a programmatic approach such as this strongly couples the validity of your XML to the validity of your program. If the process by which your XML is built is broken, <i>your program won't run</i>. This has to be a win.</p> <h2>ADDITIONAL METHODS</h2>
<pre>        my $str = $frame-&gt;formatTimeStamp($timestamp);
</pre>
<p>This method returns a scalar in the required format (defined in RFC 3339). This is a convenience method.</p>

<pre>        my $node = $frame-&gt;getNode($id);
        my $node = $frame-&gt;getNode($ns, $id);
</pre>
<p>This is another convenience method. It uses $id with the <b><i>getElementsByTagName()</i></b><i></i> method to get a list of nodes with that element name, and simply returns the first XML::LibXML::Element from the list.</p>
<p>If $ns is provided, then <b><i>getElementsByTagNameNS()</i></b><i></i> is used.</p>

<pre>        my $binary = $frame-&gt;header;
</pre>
<p>Returns a scalar containing the frame length packed into binary. This is only useful for low-level protocol stuff.</p>

<pre>        my $data = $frame-&gt;frame;
</pre>
<p>Returns a scalar containing the frame header (see the <b><i>header()</i></b><i></i> method above) concatenated with the XML frame itself. This is only useful for low-level protocol stuff.</p> <h2>AVAILABLE SUBCLASSES</h2>
<ul> <li>Net::EPP::Frame, the base class</li> <li>Net::EPP::Frame::Command, for EPP client command frames</li> <li>Net::EPP::Frame::Command::Check, for EPP &lt;check&gt; client commands</li> <li>Net::EPP::Frame::Command::Create, for EPP &lt;create&gt; client commands</li> <li>Net::EPP::Frame::Command::Delete, for EPP &lt;delete&gt; client commands</li> <li>Net::EPP::Frame::Command::Info, for EPP &lt;info&gt; client commands</li> <li>Net::EPP::Frame::Command::Login, for EPP &lt;login&gt; client commands</li> <li>Net::EPP::Frame::Command::Logout, for EPP &lt;logout&gt; client commands</li> <li>Net::EPP::Frame::Command::Poll, for EPP &lt;poll&gt; client commands</li> <li>Net::EPP::Frame::Command::Renew, for EPP &lt;renew&gt; client commands</li> <li>Net::EPP::Frame::Command::Transfer, for EPP &lt;transfer&gt; client commands</li> <li>Net::EPP::Frame::Command::Update, for &lt;update&gt; client commands</li> <li>Net::EPP::Frame::Greeting, for EPP server greetings</li> <li>Net::EPP::Frame::Hello, for EPP client greetings</li> <li>Net::EPP::Frame::Response, for EPP server response frames</li>
</ul>
<p>Each subclass has its own subclasses for various objects, for example Net::EPP::Frame::Command::Check::Domain creates a &quot;&lt;check&gt;&quot; frame for domain names.</p>
<p>Coverage for all combinations of command and object type is not complete, but work is ongoing.</p> <h2>COPYRIGHT</h2>
<p>This module is (c) 2008 - 2023 CentralNic Ltd and 2024 Gavin Brown. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
