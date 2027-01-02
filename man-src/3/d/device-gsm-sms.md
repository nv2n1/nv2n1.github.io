---
title: "Device::Gsm::Sms(3)"
name: "device-gsm-sms"
section: "3"
letter: "d"
url: "/docs/linux/man/3-device-gsm-sms/"
description: "Device::Gsm::Sms – SMS message internal class that represents a single text SMS message"
---

<p>Device::Gsm::Sms – SMS message internal class that represents a single text SMS message</p> <h2>SYNOPSIS</h2>
<pre><code>    # A list of Device::Gsm::Sms messages is returned by
    # Device::Gsm messages() method.
    use Device::Gsm;
    ...
    @sms = $gsm-&gt;messages();
    if( @sms ) {
        foreach( @sms ) {
            print $msg-&gt;storage()   , "\n";
            print $msg-&gt;recipient() , "\n";
            print $msg-&gt;sender()    , "\n";
            print $msg-&gt;content()   , "\n";
            print $msg-&gt;time()      , "\n";
            print $msg-&gt;type()      , "\n";
        }
    }
    # Or you can instance a sms message from raw PDU data
    my $msg = new Device::Gsm::Sms(
        header =&gt; '+CMGL: ...',
        pdu    =&gt; `[encoded pdu data]',
        storage=&gt; 'ME', # or 'SC'
    );
    if( defined $msg ) {
        print $msg-&gt;recipient() , "\n";
        print $msg-&gt;sender()    , "\n";
        print $msg-&gt;content()   , "\n";  # or $msg-&gt;text()
        print $msg-&gt;time()      , "\n";
        print $msg-&gt;type()      , "\n";
    }
        $msg-&gt;delete();</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Device::Gsm::Sms&quot; class implements very basic SMS message object, that can be used to decode &quot;+CMGL&quot; GSM command response to build a more friendly high-level object.</p> <h2>METHODS</h2>
<p>The following is a list of methods applicable to &quot;Device::Gsm::Sms&quot; objects.</p> <h3><b>content()</b></h3>
<p>See <b>text()</b> method.</p> <h3><b>decode()</b></h3>
<p>Starts the decoding process of pdu binary data. If decoding process ends in success, return value is true and sms object is filled with all proper values.</p>
<p>If decoding process has errors or pdu data is not provided, return value is 0 (zero).</p> <h3><b>delete()</b></h3>
<p>Delete the current SMS message from sim card. Example:</p>

<pre>    $gsm = Device::Gsm-&gt;new();
    ...
    my @msg = $gsm-&gt;messages();
    $msg[0] &amp;&amp; $msg[0]-&gt;delete();
</pre> <h3><b>new()</b></h3>
<p>Basic constructor. You can build a new &quot;Device::Gsm::Sms&quot; object from the raw <b>+CMGL</b> header and <b>PDU</b> data. Those data is then decoded and a new sms object is instanced and all information filled, to be available for subsequent method calls.</p>
<p>The allowed parameters to <b>new()</b> method are:</p>
<dl> 
<dt>header</dt> 
<dd>This is the raw <b>+CMGL</b> header string as modem outputs when you issue a <b>+CMGL</b> command</dd> 
<dt>pdu</dt> 
<dd>Binary encoded sms data</dd> 
<dt>storage</dt> 
<dd>Tells which storage to delete the message from. Check the documentation of your phone to know valid storage values. Default values are:</dd>
</dl> <dl> 
<dt>&quot;ME&quot;</dt> 
<dd>Deletes messages from gsm phone memory.</dd> 
<dt>&quot;SC&quot;</dt> 
<dd>Deletes messages from sim card.</dd>
</dl>  <h3><b>index()</b></h3>
<p>Returns the sms message index number, that is the position of message in the internal device memory or sim card. This number is used for example to delete the message.</p>

<pre>    my $gsm = Device::Gsm-&gt;new(port=&gt;'/dev/ttyS0');
    ...
    my @messages = $gsm-&gt;messages();
    ...
    # Delete the first returned message
    my $msg = shift @messages;
    $gsm-&gt;delete_sms( $msg-&gt;index() );
</pre> <h3><b>recipient()</b></h3>
<p>Returns the sms recipient number (destination address = DA) as string (ex.: +39012345678).</p> <h3><b>sender()</b></h3>
<p>Returns the sms sender number (originating address = OA) as string.</p> <h3><b>status()</b></h3>
<p>Status of the message can be one value from the following list:</p> <h3><b>storage()</b></h3>
<p>Returns the storage where SMS has been read from.</p> <h3><b>text()</b></h3>
<p>Returns the textual content of sms message.</p> <h3><b>token()</b></h3>
<p>Returns the given PDU token of the decoded message (internal usage).</p> <h3><b>type()</b></h3>
<p>SMS messages can be of two types: SMS_SUBMIT and SMS_DELIVER, that are defined by two constants with those names. <b>type()</b> method returns one of these two values.</p>
<p>Example:</p>

<pre>        if( $sms-&gt;type() == Device::Gsm::Sms::SMS_DELIVER ) {
                # ...
        }
        elsif( $sms-&gt;type() == Device::Gsm::Sms::SMS_SUBMIT ) {
                # ...
        }
</pre> <h2>REQUIRES</h2>
<dl> 
<dt>•</dt> 
<dd>Device::Gsm</dd>
</dl> <h2>EXPORTS</h2>
<p>None</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Complete and proof-read documentation and examples</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Device::Gsm::Sms - SMS message simple class that represents a text SMS message</p>
<p>Copyright (C) 2002-2015 Cosimo Streppone, cosimo@cpan.org</p>
<p>This program is free software; you can redistribute it and/or modify it only under the terms of Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the Perl licensing terms for details.</p> <h2>AUTHOR</h2>
<p>Cosimo Streppone, cosimo@cpan.org</p> <h2>SEE ALSO</h2>
<p>Device::Gsm, <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
