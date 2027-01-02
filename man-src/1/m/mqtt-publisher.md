---
title: "mqtt-publisher(1)"
name: "mqtt-publisher"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mqtt-publisher/"
description: "mqtt-publisher – send HAL pin data to MQTT broker periodically"
---

<p>mqtt-publisher – send HAL pin data to MQTT broker periodically</p> <h2>SYNOPSIS</h2>
<pre><code>loadusr -W mqtt-publisher [options] keys=pin1[,pin2...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mqtt-publisher</b> is a non-realtime program that reads HAL values periodically and passes the values to a MQTT broker.</p>
<p>When specifying the MQTT settings in the INI file, this is the recommended setup:</p>
<p>HAL file:</p>
 <pre>loadusr -W mqtt-publisher [MQTT]DRYRUN --mqtt-broker=[MQTT]BROKER \
  --mqtt-user=[MQTT]USERNAME --mqtt-password=[MQTT]PASSWORD keys=halui.estop.is-activated</pre> <p>INI file:</p>
 <pre>[MQTT]
DRYRUN = --dryrun
BROKER = broker.local
USERNAME = username
PASSWORD = password</pre> <p>This component need the Paho python library installed to function. On debian this is available from the python3-paho-mqtt package.</p> <h2>OPTIONS</h2>
<p><b>keys</b>=<i>pin1[,pin2,...]</i></p>
<p>The name of HAL pins, signals and other values to publish using MQTT. The names are also used as the JSON keys in the MQTT message published with the broker. If multiple &quot;keys=&quot; options are specified, the lists are merged.</p>
<p><b>--dryrun</b></p>
<p>Do not set up MQTT connection, only print message to stdout. Useful for debugging and testing.</p>
<p><b>--mqtt-broker</b>=<i>FQDN</i></p>
<p>The fully qualified DNS name of the MQTT broker. The default broker name is &quot;localhost&quot;.</p>
<p><b>--mqtt-port</b>=<i>PORTNUMBER</i></p>
<p>The port to use of the MQTT broker. The default port is 1883.</p>
<p><b>--mqtt-user</b>=<i>USERNAME</i></p>
<p>The user name to use when connecting to the MQTT broker.</p>
<p><b>--mqtt-password</b>=<i>PASSWORD</i></p>
<p>The password to use when connecting to the MQTT broker.</p>
<p><b>--mqtt-prefix</b>=<i>PREFIX</i></p>
<p>The MQTT prefix/topic to use when publishing to the MQTT broker. The default prefix is &quot;devices/linuxcnc/machine&quot;.</p> <h2>FUNCTIONS</h2>
<p><b>mqtt-publisher</b></p>
<p>The loop reading HAL values and publishing MQTT messages.</p> <h2>PINS</h2>
<p><b>mqtt-publisher</b>.<b>enable</b> bit input</p>
<p>When TRUE, publish messages to MQTT broker. When FALSE, do not publish messages. Default is TRUE.</p>
<p><b>mqtt-publisher</b>.<b>period</b> u32 input</p>
<p>The number of seconds to sleep between publishing MQTT messages to the broker. Default is 10 seconds.</p>
<p><b>mqtt-publisher</b>.<b>lastpublish</b> u32 output</p>
<p>When the last MQTT publication was published in number of seconds since EPOC. If no publication has taken place, the value is zero.</p> <h2>EXAMPLES</h2>
<p>Any set of HAL pins and signals can be published. This setup might be a useful starting point:</p>
 <pre>loadusr -W mqtt-publisher \
  [MQTT]DRYRUN \
  --mqtt-broker=[MQTT]BROKER
  --mqtt-user=[MQTT]USERNAME \
  --mqtt-password=[MQTT]PASSWORD \
  keys=halui.axis.a.pos-feedback,halui.axis.b.pos-feedback,\
halui.axis.c.pos-feedback,halui.axis.u.pos-feedback,\
halui.axis.v.pos-feedback,halui.axis.w.pos-feedback,\
halui.axis.x.pos-feedback,halui.axis.y.pos-feedback,\
halui.axis.z.pos-feedback \
  keys=halui.estop.is-activated, halui.joint.0.is-homed,\
halui.joint.1.is-homed,halui.joint.2.is-homed,halui.joint.3.is-homed,\
halui.joint.4.is-homed,halui.joint.5.is-homed,halui.joint.6.is-homed,\
halui.joint.7.is-homed,halui.joint.8.is-homed \
  keys=halui.machine.is-on,halui.max-velocity.value,halui.mode.is-auto,
halui.mode.is-manual,halui.mode.is-mdi,halui.mode.is-teleop,
halui.program.is-running</pre> <p>Note: It is recommended to use the line continuation character &quot;\&quot; as shown here to improve readability. But note that spaces must be left in to delimit options, and must not be included (including at the beginning of a line) inside a single option.</p>
<p>HAL limits a single option/token (for example &quot;keys=&quot;) to 255 characters. To work around this issue use multiple &quot;keys=&quot; entries as shown.</p> <h2>SEE ALSO</h2>
<p><b>hal</b>(3hal)</p> <h2>AUTHOR</h2>
<p>Component and documentation created by Petter Reinholdtsen, as part of the LinuxCNC project.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Petter Reinholdtsen. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
