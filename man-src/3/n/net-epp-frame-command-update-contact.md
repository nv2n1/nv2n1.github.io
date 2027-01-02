---
title: "Net::EPP::Frame::Command::Update::Contact(3)"
name: "net-epp-frame-command-update-contact"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-update-contact/"
description: "Net::EPP::Frame::Command::Update::Contact – an instance of Net::EPP::Frame::Command::Update for contact objects."
---

<p>Net::EPP::Frame::Command::Update::Contact – an instance of Net::EPP::Frame::Command::Update for contact objects.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame::Command::Update::Contact;
        use strict;
        my $info = Net::EPP::Frame::Command::Update::Contact-&gt;new;
        $info-&gt;setContact('REG-12345');
        print $info-&gt;toString(1);</code></pre><p>This results in an XML document like this:</p><pre><code>        &lt;?xml version="1.0" encoding="UTF-8"?&gt;
        &lt;epp xmlns="urn:ietf:params:xml:ns:epp-1.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="urn:ietf:params:xml:ns:epp-1.0
          epp-1.0.xsd"&gt;
            &lt;command&gt;
              &lt;info&gt;REG-12345
                &lt;contact:update
                  xmlns:contact="urn:ietf:params:xml:ns:contact-1.0"
                  xsi:schemaLocation="urn:ietf:params:xml:ns:contact-1.0
                  contact-1.0.xsd"&gt;
                    &lt;contact:id&gt;example-1.tldE&lt;lt&gt;/contact:id&gt;
                &lt;/contact:update&gt;
              &lt;/info&gt;
              &lt;clTRID&gt;0cf1b8f7e14547d26f03b7641660c641d9e79f45&lt;/clTRIDE&lt;gt&gt;
            &lt;/command&gt;
        &lt;/epp&gt;</code></pre><h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Update&gt;
                    +----L&lt;Net::EPP::Frame::Command::Update::Contact&gt;
</pre> <h2>METHODS</h2>
<pre>        $frame-&gt;setContact($id);
</pre>
<p>This specifies the contact object to be updated.</p>

<pre>        $frame-&gt;chgVoice($voice);
</pre>
<p>Change the contacts voice number.</p>

<pre>        $frame-&gt;chgFax($fax);
</pre>
<p>Change the contacts voice number.</p>

<pre>        $frame-&gt;chgEmail($email);
</pre>
<p>Change the contacts email.</p>

<pre>        $frame-&gt;addStatus($type, $info);
</pre>
<p>Add a status of $type with the optional extra $info.</p>

<pre>        $frame-&gt;remStatus($type);
</pre>
<p>Remove a status of $type.</p>

<pre>        $frame-&gt;chgAuthinfo($auth);
</pre>
<p>Change the authinfo.</p>
