---
title: "Net::EPP::Frame::Command::Check::Contact(3)"
name: "net-epp-frame-command-check-contact"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-epp-frame-command-check-contact/"
description: "Net::EPP::Frame::Command::Check::Contact – an instance of Net::EPP::Frame::Command::Check for contact objects."
---

<p>Net::EPP::Frame::Command::Check::Contact – an instance of Net::EPP::Frame::Command::Check for contact objects.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::EPP::Frame::Command::Check::Contact;
        use strict;
        my $check = Net::EPP::Frame::Command::Check::Contact-&gt;new;
        $check-&gt;addContact('contact-id-01');
        $check-&gt;addContact('contact-id-02');
        $check-&gt;addContact('contact-id-03');
        print $check-&gt;toString(1);</code></pre><p>This results in an XML document like this:</p><pre><code>        &lt;?xml version="1.0" encoding="UTF-8"?&gt;
        &lt;epp xmlns="urn:ietf:params:xml:ns:epp-1.0"
          xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:schemaLocation="urn:ietf:params:xml:ns:epp-1.0
          epp-1.0.xsd"&gt;
            &lt;command&gt;
              &lt;check&gt;
                &lt;contact:check
                  xmlns:contact="urn:ietf:params:xml:ns:contact-1.0"
                  xsi:schemaLocation="urn:ietf:params:xml:ns:contact-1.0
                  contact-1.0.xsd"&gt;
                    &lt;contact:id&gt;contact-id-01E&lt;lt&gt;/contact:id&gt;
                    &lt;contact:id&gt;contact-id-02E&lt;lt&gt;/contact:id&gt;
                    &lt;contact:id&gt;contact-id-03E&lt;lt&gt;/contact:id&gt;
                &lt;/contact:check&gt;
              &lt;/check&gt;
              &lt;clTRID&gt;0cf1b8f7e14547d26f03b7641660c641d9e79f45&lt;/clTRIDE&lt;gt&gt;
            &lt;/command&gt;
        &lt;/epp&gt;</code></pre><h2>OBJECT HIERARCHY</h2>
<pre>    L&lt;XML::LibXML::Node&gt;
    +----L&lt;XML::LibXML::Document&gt;
        +----L&lt;Net::EPP::Frame&gt;
            +----L&lt;Net::EPP::Frame::Command&gt;
                +----L&lt;Net::EPP::Frame::Command::Check&gt;
                    +----L&lt;Net::EPP::Frame::Command::Check::Contact&gt;
</pre> <h2>METHODS</h2>
<pre>        $frame-&gt;addContact($contact_id);
</pre>
<p>This adds a contact ID to the list of contacts to be checked.</p>
