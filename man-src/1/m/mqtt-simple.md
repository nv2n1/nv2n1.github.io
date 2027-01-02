---
title: "mqtt-simple(1)"
name: "mqtt-simple"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mqtt-simple/"
description: "mqtt-simple – Very simple MQTT implementation"
---

<p>mqtt-simple – Very simple MQTT implementation</p> <h2>SYNOPSIS</h2>
<pre><code> mqtt-simple -h mqtt.example.org -c -s "sensors/#" -s "debug/#" -s "#"
 mqtt-simple -h mqtt.example.org -p "example/unretained" -m "message"
 mqtt-simple -h mqtt.example.org -r -p "example/retained" -m "message"
 tail -f logfile | mqtt-simple -h mqtt.example.org -p "log/example"
 mqtt-simple --ssl --insecure ...
 mqtt-simple --ssl --ca ca.crt --cert client.crt --key client.key</code></pre><h2>DESCRIPTION</h2>
<p>This is just a simple utility program. It doesn't do much. Specifically, all the QoS features are unsupported. Also, don't expect fancy error messages and such :-)</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt>-h --host <i>address</i>[:<i>port</i>]</dt> 
<dd>MQTT server to connect to, required.</dd> 
<dt>-p --publish <i>topic</i></dt> 
<dd>Publish a message. Uses the message given with &quot;-m&quot;, or will read lines from <b>stdin</b>, and publish a message for each given line.</dd> 
<dt>-m --message <i>message</i></dt> 
<dd>Message to publish. Requires &quot;-p&quot;.</dd> 
<dt>-r --retain</dt> 
<dd>Causes messages published with &quot;-p&quot; to have the &quot;retain&quot; flag on.</dd> 
<dt>-s --subscribe <i>filter</i></dt> 
<dd>Subscribe to the given topic filter. Use the standard MQTT wildcards like &quot;+&quot; and &quot;#&quot;. Outputs matching published messages on <b>stdout</b>. Can be given multiple times.</dd> 
<dt>-e --except <i>filter</i></dt> 
<dd>Suppress published messages that match <i>filter</i>. Can be given multiple times.</dd> 
<dt>--count <i>number</i></dt> 
<dd>Quit after receiving <i>number</i> messages.</dd> 
<dt>--message-only</dt> 
<dd>Output only the message values, without the topics.</dd> 
<dt>-1 --one</dt> 
<dd>Shortcut for &quot;--count 1 --message-only&quot;.</dd> 
<dt>--color</dt> 
 
<dt>--no-color</dt> 
<dd>For each given &quot;-s&quot;, print the matching topic in a different color. Note that the first matching topic will be used for color selection, so specify the topics with the most specific one first, the least specific one (like &quot;#&quot;) last. <p>Color is enabled by default if <i>stdout</i> is a terminal.</p> </dd> 
<dt>--raw</dt> 
<dd>Pass ASCII control characters unaltered. By default, they're replaced by &quot;^@&quot; notation or, when &quot;--color&quot; is enabled, reverse video characters. For example, an ASCII newline would be displayed as &quot;^J&quot; unless &quot;--raw&quot; is used.</dd> 
<dt>-d --datetime <i>format</i></dt> 
<dd>Prefix messages with a timestamp. Optionally, a <i>format</i> for &quot;strftime&quot; can be supplied.</dd> 
<dt>-u --user --username <i>username</i></dt> 
<dd>Specify a username. Overrides the environment variable &quot;MQTT_SIMPLE_USERNAME&quot;.</dd> 
<dt>--pass --password <i>password</i></dt> 
<dd>Specify a password. Overrides the environment variable &quot;MQTT_SIMPLE_PASSWORD&quot;.</dd>
</dl> <h3>SSL options</h3>
<dl> 
<dt>--ssl</dt> 
<dd>Use SSL instead of unencrypted connection.</dd> 
<dt>--insecure</dt> 
<dd>Disable SSL certificate validation and enable clear text passwords. Useful for testing, bad idea in production. <p>Overrides the environment variables &quot;MQTT_SIMPLE_SSL_INSECURE&quot; and &quot;MQTT_SIMPLE_ALLOW_INSECURE_LOGIN&quot;.</p> </dd> 
<dt>--ca <i>path</i></dt> 
<dd>The Certificate Authority to validate against. <i>path</i> can be a file or a directory. If unspecified, IO::Socket::SSL attempts to use the system wide CA configuration. <p>Overrides the environment variable &quot;MQTT_SIMPLE_SSL_CA&quot;.</p> </dd> 
<dt>--cert <i>path</i></dt> 
 
<dt>--key <i>path</i></dt> 
<dd>A client certificate with its key. <p>Override the environment variables &quot;MQTT_SIMPLE_SSL_CERT&quot; and &quot;MQTT_SIMPLE_SSL_KEY&quot;.</p> </dd>
</dl> <h2>LICENSE</h2>
<p>Pick your favourite OSI approved license :)</p>
<p>http://www.opensource.org/licenses/alphabetical</p> <h2>AUTHOR</h2>
<p>Juerd Waalboer &lt;juerd@tnx.nl&gt;</p> <h2>SEE ALSO</h2>
<p>Net::MQTT::Simple</p>
