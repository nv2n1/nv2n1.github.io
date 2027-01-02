---
title: "Net::MQTT::Simple(3)"
name: "net-mqtt-simple"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-mqtt-simple/"
description: "Net::MQTT::Simple – Minimal MQTT version 3 interface"
---

<p>Net::MQTT::Simple – Minimal MQTT version 3 interface</p> <h2>SYNOPSIS</h2>
<pre><code>    # One-liner that publishes sensor values from STDIN
    perl -MNet::MQTT::Simple=mosquitto.example.org \
         -nle'retain "topic/here" =&gt; $_'
    # Functional (single server only)
    use Net::MQTT::Simple "mosquitto.example.org";
    publish "topic/here" =&gt; "Message here";
    retain  "topic/here" =&gt; "Retained message here";
    my $value = mqtt_get "topic/here";
    my @values = mqtt_get [ "topic/one", "topic/two" ];
    # Object oriented (supports subscribing to topics)
    use Net::MQTT::Simple;
    my $mqtt = Net::MQTT::Simple-&gt;new("mosquitto.example.org");
    my $value = $mqtt-&gt;get("topic/here");
    my @values = $mqtt-&gt;get([ "topic/one", "topic/two" ]);
    $mqtt-&gt;publish("topic/here" =&gt; "Message here");
    $mqtt-&gt;retain( "topic/here" =&gt; "Message here");
    $mqtt-&gt;subscribe("topic/here" =&gt; sub {
        my ($topic, $message) = @_;
        ...
    });
    $mqtt-&gt;run(
        "sensors/+/temperature" =&gt; sub {
            my ($topic, $message) = @_;
            die "The building's on fire" if $message &gt; 150;
        },
        "#" =&gt; sub {
            my ($topic, $message) = @_;
            print "[$topic] $message\n";
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module consists of only one file and has no dependencies except core Perl modules, making it suitable for embedded installations where CPAN installers are unavailable and resources are limited.</p>
<p>Only basic MQTT functionality is provided; if you need more, you'll have to use the full-featured Net::MQTT instead.</p>
<p>Connections are set up on demand, automatically reconnecting to the server if a previous connection had been lost.</p>
<p>Because sensor scripts often run unattended, connection failures will result in warnings (on STDERR if you didn't override that) without throwing an exception.</p>
<p>Please refer to Net::MQTT::Simple::SSL for more information about encrypted and authenticated connections.</p> <h3>Functional interface</h3>
<p>This will suffice for most simple sensor scripts. A socket is kept open for reuse until the script has finished. The functional interface cannot be used for subscriptions, only for publishing.</p>
<p>Instead of requesting symbols to be imported, provide the MQTT server on the &quot;use Net::MQTT::Simple&quot; line. A non-standard port can be specified with a colon. The functions &quot;publish&quot;, &quot;retain&quot;, and &quot;mqtt_get&quot; will be exported, that will call the methods &quot;publish&quot;, &quot;retain&quot;, and &quot;get&quot;.</p> <h3>Object oriented interface</h3>
<p><i>new(server[, sockopts])</i></p>
<p>Specify the server (possibly with a colon and port number) to the constructor, &quot;Net::MQTT::Simple-&gt;new&quot;. The socket is disconnected when the object goes out of scope.</p>
<p>Optionally, a reference to a hash of socket options can be passed. Options specified in this hash are passed on to the socket constructor.</p>
<p><i>last_will([$topic, </i><i>$message</i><i>[, </i><i>$retain</i><i>]])</i></p>
<p>Set a &quot;Last Will and Testament&quot;, to be used on subsequent connections. Note that the last will cannot be updated for a connection that is already established.</p>
<p>A last will is a message that is published by the broker on behalf of the client, if the connection is dropped without an explicit call to &quot;disconnect&quot;.</p>
<p>Without arguments, returns the current values without changing the active configuration.</p>
<p>When the given topic and message are both undef, the last will is deconfigured. In other cases, only arguments which are &quot;defined&quot; are updated with the given value. For the first setting, the topic is mandatory, the message defaults to an empty string, and the retain flag defaults to false.</p>
<p>Returns a list of the three values in the same order as the arguments.</p>
<p><i>login($username[, </i><i>$password</i><i>])</i></p>
<p>Sets authentication credentials, to be used on subsequent connections. Note that the credentials cannot be updated for a connection that is already established.</p>
<p>The username is text, the password is binary.</p>
<p>See Net::MQTT::Simple::SSL for information about secure connections. To enable insecure password authenticated connections, set the environment variable MQTT_SIMPLE_ALLOW_INSECURE_LOGIN to a true value.</p>
<p>Returns the username.</p> <h2>DISCONNECTING GRACEFULLY</h2> <h3>disconnect</h3>
<p>Performs a graceful disconnect, which ensures that the server does NOT send the registered &quot;Last Will&quot; message.</p>
<p>Subsequent calls that require a connection, will cause a new connection to be set up.</p> <h2>PUBLISHING MESSAGES</h2>
<p>The two methods for publishing messages are the same, except for the state of the &quot;retain&quot; flag.</p> <h3>retain(topic, message)</h3>
<p>Publish the message with the &quot;retain&quot; flag on. Use this for sensor values or anything else where the message indicates the current status of something.</p>
<p>To discard a retained topic, provide an empty or undefined message.</p> <h3>publish(topic, message)</h3>
<p>Publishes the message with the &quot;retain&quot; flag off. Use this for ephemeral messages about events that occur (like that a button was pressed).</p> <h2>SUBSCRIPTIONS</h2>
<p>Note that any one topic should be used with &quot;subscribe&quot;, &quot;once&quot;, or &quot;get&quot;, but not multiple methods simultaneously.</p> <h3>subscribe(topic, handler[, topic, handler, ...])</h3>
<p>Subscribes to the given topic(s) and registers the callbacks. Note that only the first matching handler will be called for every message, even if filter patterns overlap.</p> <h3>unsubscribe(topic[, topic, ...])</h3>
<p>Unsubscribes from the given topic(s) and unregisters the corresponding callbacks. The given topics must exactly match topics that were previously used with the &quot;subscribe&quot; method.</p> <h3>once(topic, handler)</h3>
<p>Subscribes to a topic, and unsubscribes from that topic after the first message that matches the topic has been received and the handler has been called.</p> <h3>get(topics[, timeout])</h3>
<p>Returns the first message received for one or more topics. Specifically useful when combined with retained messages.</p>
<p>When given a single topic (string), returns the single message.</p>
<p>When given multiple topics (reference to an array of strings), returns a reference to an array of messages in scalar context, or the messages themselves in list context.</p>
<p>The timeout is expressed in whole seconds and defaults to 1. The actual time waited may be up to 1 second longer than specified.</p> <h3>run(...)</h3>
<p>Enters an infinite loop, which calls &quot;tick&quot; repeatedly. If any arguments are given, they will be passed to &quot;subscribe&quot; first.</p> <h3>tick(timeout)</h3>
<p>Test the socket to see if there's any incoming message, waiting at most <i>timeout</i> seconds (can be fractional). Use a timeout of 0 to avoid blocking, but note that blocking automatic reconnection may take place, which may take much longer.</p>
<p>If &quot;tick&quot; returns false, this means that the socket was no longer connected and that the next call will cause a reconnection attempt. However, a true value does not necessarily mean that the socket is still functional. The only way to reliably determine that a TCP stream is still connected, is to actually communicate with the server, e.g. with a ping, which is only done periodically.</p> <h2>UTILITY FUNCTIONS</h2> <h3>Net::MQTT::Simple::filter_as_regex(topic_filter)</h3>
<p>Given a valid MQTT topic filter, returns the corresponding regular expression.</p> <h2>IPv6 PREREQUISITE</h2>
<p>For IPv6 support, the module IO::Socket::IP needs to be installed. It comes with Perl 5.20 and is available from CPAN for older Perls. If this module is not available, the older IO::Socket::INET will be used, which only supports Legacy IP (IPv4).</p> <h2>MANUAL INSTALLATION</h2>
<p>If you can't use the CPAN installer, you can actually install this module by creating a directory &quot;Net/MQTT&quot; and putting &quot;Simple.pm&quot; in it. Please note that this method does not work for every Perl module and should be used only as a last resort on systems where proper installers are not available.</p>
<p>To view the list of @INC paths where Perl searches for modules, run &quot;perl -V&quot;. This list includes the current working directory (&quot;.&quot;). Additional include paths can be specified in the &quot;PERL5LIB&quot; environment variable; see perlenv.</p> <h2>NOT SUPPORTED</h2>
<dl> 
<dt>QoS (Quality of Service)</dt> 
<dd>Every message is published at QoS level 0, that is, &quot;at most once&quot;, also known as &quot;fire and forget&quot;.</dd> 
<dt>DUP (Duplicate message)</dt> 
<dd>Since QoS is not supported, no retransmissions are done, and no message will indicate that it has already been sent before.</dd> 
<dt>Large data</dt> 
<dd>Because everything is handled in memory and there's no way to indicate to the server that large messages are not desired, the connection is dropped as soon as the server announces a packet larger than 2 megabytes.</dd> 
<dt>Validation of server-to-client communication</dt> 
<dd>The MQTT spec prescribes mandatory validation of all incoming data, and disconnecting if anything (really, anything) is wrong with it. However, this minimal implementation silently ignores anything it doesn't specifically handle, which may result in weird behaviour if the server sends out bad data. <p>Most clients do not adhere to this part of the specifications.</p> </dd>
</dl> <h2>CAVEATS</h2> <h3>Automatic reconnection</h3>
<p>Connection and reconnection are handled automatically, but without retries. If anything goes wrong, this will cause a single reconnection attempt before the following action. For example, if sending a message fails because of a disconnected socket, the message will not be resent, but the next message might succeed. Only one new connection attempt is done per approximately 5 seconds. This behaviour is intended.</p> <h3>Unicode</h3>
<p>This module uses the proper Perl Unicode abstractions for parts that according to the MQTT specification are UTF-8 encoded. This includes <i>topic</i>s, but not <i>message</i>s. Published messages are binary data, which you may have to encode and decode yourself.</p>
<p>This means that if you have UTF-8 encoded string literals in your code, you should &quot;use utf8;&quot; and that any of those strings which is a <i>message</i> will need to be encoded by you, for example with &quot;utf8::encode($message);&quot;.</p>
<p>It also means that a <i>message</i> should never contain any character with an ordinal value of greater than 255, because those cannot be used in binary communication. If you're passing non-ASCII text strings, encode them before publishing, decode them after receiving. A character greater than 255 results in a warning</p>

<pre>    Wide character in publish at yourfile.pl line 42.
</pre>
<p>while the UTF-8 encoded data is passed through. To get rid of the warning, use &quot;utf8::encode($message);&quot;.</p> <h2>LICENSE</h2>
<p>This software may be redistributed under the terms of the GPL, LGPL, modified BSD, or Artistic license, or any of the other OSI approved licenses listed at http://www.opensource.org/licenses/alphabetical. Distribution is allowed under all of these licenses, or any smaller subset of multiple or just one of these licenses.</p>
<p>When using a packaged version, please refer to the package metadata to see under which license terms it was distributed. Alternatively, a distributor may choose to replace the LICENSE section of the documentation and/or include a LICENSE file to reflect the license(s) they chose to redistribute under.</p> <h2>AUTHOR</h2>
<p>Juerd Waalboer &lt;juerd@tnx.nl&gt;</p> <h2>SEE ALSO</h2>
<p>Net::MQTT, Net::MQTT::Simple::SSL</p>
