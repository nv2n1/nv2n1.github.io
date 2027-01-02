---
title: "jack-osc(1)"
name: "jack-osc"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-osc/"
description: "jack-osc – JACK Transport Publication Daemon"
---

<p>jack-osc – JACK Transport Publication Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>jack-osc [options]</code></pre><h2>OPTIONS</h2>
<p><b>-c</b> : Set the drift correction interval in periods (default=64). <b>-p</b> : Set the port number (default=57130).</p> <h2>DESCRIPTION</h2>
<p>jack-osc publishes the transport state of the local JACK server as OSC packets over a UDP connection. jack-osc allows any OSC enabled application to act as a JACK transport client, receiving sample accurate pulse stream timing data, and monitoring and initiating transport state change.</p>
<p>Clients request to receive timing and change notification packets by sending a &quot;request notification&quot; packet, <i>/receive</i>, to the jack-osc server. This packet has the form</p>
 <pre>/receive category</pre> <p>where category is a bit mask that indicates what categories of notification packets are requested. The bit locations are:</p>
<p>Category Mask -------- ---- REQUEST_TICK 0x0000001 REQUEST_PULSE 0x0000002 REQUEST_CORRECTION 0x0000004 REQUEST_TRANSPORT 0x0000008 REQUEST_ALL 0xFFFFFFF</p>
<p>Clients request notification messages to be sent to an address that is not that of the packet that requests the notification by sending a &quot;request notification at&quot; packet, <i>/receive_at</i>. This packet has the form</p>
 <pre>/receive_at category port-number host-name</pre> <p>where category is as for <i>/receive</i> and where port-number and host-name give the address that notification should be sent to.</p>
<p>Once a client is registered subsequent <i>/receive</i> and <i>/receive_at</i> messages edit the category value for that client. To delete the client from the register send a request with a category value of negative one.</p>
<p>After requesting notification the client will receive all relevant timing packets sent by the server. All jack-osc timing packets are sent at the start of a JACK period as OSC message and have the same shape:</p>
 <pre>tag ntp utc frm arg...</pre> <p>where tag is the command name, and ntp, utc and frm are time stamps that indicate the same time point, the start of the JACK period when the packet was sent. ntp is an unsigned 64bit integer NTP value. utc is a double precision real valued representation of the UTC time. frm is a signed 64bit integer frame counter the absolute value of which is not defined but which increments synchronously with the ntp and utc time stamps. arg... is the set of tag specific arguments.</p>
<p>The timing packets sent by jack-osc are:</p>
<p>/pulse ntp utc frm p-ntp p-utc p-frm pulse : Pulse Location. This packet indicates that the nearest frame to the integer pulse pulse occurs at the time given by the time stamps p-ntp, p-utc and p-frm. The pulse number is one based. This packet is sent at the start of the JACK period in which the integer pulse will occur. This packet is not sent if the transport is stopped. This packet is sent before the <i>/tick</i> packet for the same period.</p>
<p>/tick ntp utc frm frame pulse : Period Tick. This packet is sent once per JACK period. The integer value frame is the transport location in frames, the double precision real value pulse is the transport location in pulses. The pulse value is read from an accumulator and is approximate only, the accumulator is corrected at each integer pulse location.</p>
<p>/drift ntp utc frm ntp-dif utc-dif : Drift Correction. This packet is sent whenever the clock drift correction is run. The frequency of this is set by the <b>-c</b> option to the jack-osc server. The integer value ntp-dif is the NTP form of the corrected drift value and utc-dif the UTC form. Since JACK is a sample clock there is no frame drift value.</p>
<p>The state change packets sent by jack-osc are:</p>
<p>/transport ntp utc frm fps ppm ppc pt state : Transport state change. This packet is sent whenever the JACK transport changes. The double precision real value fps is the sample rate in frames per second. The double precision real value ppm is the tempo in pulses per minute. The double precision real value ppc is the measure length in pulses per cycle. The double precision real value pt is the pulse type. The integer value state is zero if the transport has stopped and one if it has started. See also the <i>/status</i> message described below.</p>
<p>Clients can request the current frame and pulse values by sending a <i>/current</i> packet, which requires no argument. The replies with a <i>/current.reply</i> packet, which has the same form as a <i>/tick</i> packet. The precise interpretation of packets acquired in this manner is problematic.</p>
<p>Clients request a status packet by sending a &quot;request status&quot; packet, <i>/status</i>, which requires no argument. The server replies immediately with a status reply packet, <i>/status.reply</i>. The status packet is an OSC message and is not timestamped. It has the shape:</p>
 <pre>/status.reply fps ppm ppc pt state</pre> <p>where the argument values are as described for the <i>/transport</i> message. It is intended that a client will request a single status packet before requesting notification for all subsequent state changes.</p>
<p>Clients initiate a change in transport roll state by sending a &quot;request transport operation&quot; packet, <i>/start</i> or <i>/stop</i> to the jack-osc server. Neither requires an argument.</p>
<p>Clients initiate a change in transport location by sending a &quot;request locate operation&quot; packet, <i>/locate</i>, to the jack-osc server. It has the shape:</p>
 <pre>/locate location</pre> <p>where the single precision real value location is the requested transport location in seconds.</p>
<p>Clients can connect and disconnect ports by sending <i>/connect</i> and <i>/disconnect</i> messages to the jack-osc server. Both have the shape:</p>
 <pre>/[dis]connect left right</pre> <p>jack-osc implements only a subset of the OSC protocol. In particular it does not implement the patten matching rules and does not implement a scheduler for incoming messages.</p>
<p>jack-osc drops all unrecognized incoming packets.</p> <h2>AUTHOR</h2>
<p>Rohan Drape http://rd.slavepianos.org/</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-jackd/">jackd</a>(1), OSC(7) http://opensoundcontrol.org/</p> <h2>AUTHOR</h2>
<p><b>Rohan Drape</b> &lt;rd@slavepianos.org&gt;</p>
<p>Author.</p>
