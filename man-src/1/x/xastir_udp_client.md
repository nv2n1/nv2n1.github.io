---
title: "xastir_udp_client(1)"
name: "xastir_udp_client"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xastir_udp_client/"
description: "xastir_udp_client – send simple messages to xastir for APRS(tm) network."
---

<p>xastir_udp_client – send simple messages to xastir for APRS(tm) network.</p>
 <h2>SYNOPSIS</h2>
<pre><code>xastir_udp_client &lt;hostname&gt; &lt;port&gt; &lt;callsign&gt; &lt;passcode&gt; {-identify | [-to_rf] &lt;message&gt;}</code></pre><h2>DESCRIPTION</h2>
<p>xastir_udp_client sends packets into the UDP listening port of an enabled xastir instance.</p>
 <h2>EXAMPLES</h2><p> xastir_udp_client localhost 2023 &lt;callsign&gt; &lt;passcode&gt; &quot;APRS Packet Goes Here&quot;</p>
<p>Currently that will inject the packet into Xastir's decoding routines and send it to any TCP-connected clients. It will also igate it to the INET if you have igating enabled. It will send the packet out the RF ports as third-party packets only if you add the &quot;-to_rf&quot; flag after the passcode like this:</p>
<p> <br/> xastir_udp_client localhost 2023 &lt;callsign&gt; &lt;passcode&gt; -to_rf &quot;APRS Packet&quot;</p>
<p>The UDP client is useful for generating and injecting APRS packets from external scripts. It can also be used to fetch the callsign of the remote xastir server by using the -identify flag:</p>
<p> <br/> xastir_udp_client localhost 2023 &lt;callsign&gt; &lt;passcode&gt; -identify</p>
 <h2>NOTES</h2>
<p>This is a very simple utility that provides no validation of message content. The text passed as the last argument is directly injected into Xastir's incoming data stream and processed exactly as if it had come out of a TNC.</p>
<p>As such, the text passed to it as &quot;APRS Packet&quot; must be a complete APRS packet, including FROM and TO call signs, not simply the payload. Thus to have it work properly, you should pass &quot;MYCALL-0&gt;APX219:payload goes here&quot; as the string, not &quot;payload goes here&quot; (where obviously you should replace &quot;MYCALL-0&quot; with your own callsign and SSID).</p>
<p>If the APRS payload provided is an object or item, and the call sign and SSID provided in the packet header match Xastir's exactly, then Xastir will &quot;adopt&quot; the object or item and treat it in the same manner as one that had been created in its own GUI --- that is, the object will be retransmitted with decaying intervals until deleted. This can be useful if one wishes to create objects external to Xastir and have it take control over them, but can be a bit surprising if you weren't expecting it. If you want the objects treated as Xastir's own, use the same callsign and ssid for the object as the callsign/SSID that Xastir is using, and if you DON'T want that, use a different SSID.</p>
<p>If Xastir's callsign is &quot;MYCALL-0&quot; then this invocation will create an object that will be adopted and retransmitted:</p>
<p> <br/> xastir_udp_client localhost 2023 MYCALL-0 &lt;passcode&gt; &quot;MYCALL-0&gt;APX219,WIDE2-1:;foobar *202111z3501.53N/10619.04W/&quot;</p>
<p>while this invocation will create an object that will only be transmitted once and not adopted:</p>
<p> <br/> xastir_udp_client localhost 2023 MYCALL-0 &lt;passcode&gt; &quot;MYCALL-1&gt;APX219,WIDE2-1:;foobar *202111z3501.53N/10619.04W/&quot;</p>
 <h2>SEE ALSO</h2>
<p>xastir help file <br/>
</p>
<p><b>APRS[tm]</b> is a Trademark of Bob Bruninga, his home page is at &quot;http://www.aprs.org/aprs.html&quot;</p> <h2>COPYING</h2>
<p>Copyright (C) 1999,2000 Frank Giannandrea KC2GJS <br/> Copyright (C) 2000-2026 The Xastir Group</p>
