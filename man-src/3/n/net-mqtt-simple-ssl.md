---
title: "Net::MQTT::Simple::SSL(3)"
name: "net-mqtt-simple-ssl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-mqtt-simple-ssl/"
description: "Net::MQTT::Simple::SSL – Minimal MQTT version 3 interface with SSL support"
---

<p>Net::MQTT::Simple::SSL – Minimal MQTT version 3 interface with SSL support</p> <h2>SYNOPSIS</h2>
<pre><code>    # Specifying SSL parameters in environment variables
    export MQTT_SIMPLE_SSL_CA=/etc/ssl/ca.crt
    export MQTT_SIMPLE_SSL_CERT=/etc/ssl/mqtt.crt
    export MQTT_SIMPLE_SSL_KEY=/etc/ssl/mqtt.key
    perl -MNet::MQTT::Simple::SSL=mosquitto.example.org \
         -nle'retain "topic/here" =&gt; $_'
    # Specifying explicit SSL parameters
    use Net::MQTT::Simple::SSL;
    my $mqtt = Net::MQTT::Simple::SSL-&gt;new("mosquitto.example.org", {
        SSL_ca_file   =&gt; '/etc/ssl/ca.crt',
        SSL_cert_file =&gt; '/etc/ssl/mqtt.crt',
        SSL_key_file  =&gt; '/etc/ssl/mqtt.key',
    });
    $mqtt-&gt;publish("topic/here" =&gt; "Message here");
    $mqtt-&gt;retain( "topic/here" =&gt; "Message here");</code></pre><h2>DESCRIPTION</h2>
<p>A subclass of Net::MQTT::Simple that adds SSL/TLS.</p>
<p>Like its base class, a server can be given on the &quot;use&quot; line, in which case &quot;publish&quot; and &quot;retain&quot; are exported so that they can be used as simple functions. This interface supports configuration via environment variables, but not via explicit options in code.</p>
<p>The object oriented interface does support explicit SSL configuration. See IO::Socket::SSL for a comprehensive overview of all the options that can be supplied to the constructor, &quot;new&quot;.</p> <h3>Environment variables</h3>
<p>Instead of explicitly specifying the SSL options in the constructor, they can be set with environment variables. These are overridden by options given to &quot;new&quot;.</p>
<dl> 
<dt>MQTT_SIMPLE_SSL_INSECURE</dt> 
<dd>Set to something other than 0 to disable SSL validation.</dd> 
<dt>MQTT_SIMPLE_SSL_CA</dt> 
<dd>Path to the CA certificate or a directory of certificates. IO::Socket::SSL can find the CA path automatically on some systems.</dd> 
<dt>MQTT_SIMPLE_SSL_CERT</dt> 
 
<dt>MQTT_SIMPLE_SSL_KEY</dt> 
<dd>Path to the client certificate file and its key file.</dd>
</dl> <h2>LICENSE</h2>
<p>This software may be redistributed under the terms of the GPL, LGPL, modified BSD, or Artistic license, or any of the other OSI approved licenses listed at http://www.opensource.org/licenses/alphabetical. Distribution is allowed under all of these licenses, or any smaller subset of multiple or just one of these licenses.</p>
<p>When using a packaged version, please refer to the package metadata to see under which license terms it was distributed. Alternatively, a distributor may choose to replace the LICENSE section of the documentation and/or include a LICENSE file to reflect the license(s) they chose to redistribute under.</p> <h2>AUTHOR</h2>
<p>Juerd Waalboer &lt;juerd@tnx.nl&gt;</p> <h2>SEE ALSO</h2>
<p>Net::MQTT::Simple</p>
