---
title: "libpipewire-module-rtp-sap(7)"
name: "libpipewire-module-rtp-sap"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-rtp-sap/"
description: "libpipewire-module-rtp-sap – SAP Announce and create RTP streams"
---

<p>libpipewire-module-rtp-sap – SAP Announce and create RTP streams</p> <h2>DESCRIPTION</h2>
<p>The rtp-sap module announces RTP streams that match the rules with the announce-stream action.</p>

<p>It will create source RTP streams that are announced with SAP when they match the rule with the create-stream action.</p>

<p>If no stream.rules are given, it will announce all streams with sess.sap.announce = true and it will create a receiver for all announced streams.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-rtp-sap</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>local.ifname = &lt;str&gt;: interface name to use</li> <li>sap.ip = &lt;str&gt;: IP address of the SAP messages, default &quot;224.0.0.56&quot;</li> <li>sap.port = &lt;int&gt;: port of the SAP messages, default 9875</li> <li>sap.cleanup.sec = &lt;int&gt;: cleanup interval in seconds, default 90 seconds</li> <li>source.ip =&lt;str&gt;: source IP address, default &quot;0.0.0.0&quot;</li> <li>net.ttl = &lt;int&gt;: TTL to use, default 1</li> <li>net.loop = &lt;bool&gt;: loopback multicast, default false</li> <li>stream.rules = &lt;rules&gt;: match rules, use create-stream and announce-stream actions</li> <li>sap.max-sessions = &lt;int&gt;: maximum number of concurrent send/receive sessions to track</li> <li>sap.preamble-extra = [strings]: extra attributes to add to the atomic SDP preamble</li> <li>sap.end-extra = [strings]: extra attributes to add to the end of the SDP message</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<dl> 
<dt>•</dt> 
<dd><b>remote.name</b></dd>
</dl> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-rtp-sap.conf
context.modules = [
{   name = libpipewire-module-rtp-sap
    args = {
        #local.ifname = &quot;eth0&quot;
        #sap.ip = &quot;224.0.0.56&quot;
        #sap.port = 9875
        #sap.cleanup.sec = 5
        #source.ip = &quot;0.0.0.0&quot;
        #net.ttl = 1
        #net.loop = false
        stream.rules = [
            {   matches = [
                    # any of the items in matches needs to match, if one does,
                    # actions are emitted.
                    {   # all keys must match the value. ! negates. ~ starts regex.
                        #rtp.origin = &quot;wim 3883629975 0 IN IP4 0.0.0.0&quot;
                        #rtp.payload = &quot;127&quot;
                        #rtp.fmt = &quot;L16/48000/2&quot;
                        #rtp.session = &quot;PipeWire RTP Stream on fedora&quot;
                        #rtp.ts-offset = 0
                        #rtp.ts-refclk = &quot;private&quot;
                        sess.sap.announce = true
                    }
                ]
                actions = {
                    announce-stream = {
                    }
                }
            }
            {   matches = [
                    {   # all keys must match the value. ! negates. ~ starts regex.
                        #rtp.origin = &quot;wim 3883629975 0 IN IP4 0.0.0.0&quot;
                        #rtp.payload = &quot;127&quot;
                        #rtp.fmt = &quot;L16/48000/2&quot;
                        #rtp.session = &quot;PipeWire RTP Stream on fedora&quot;
                        #rtp.ts-offset = 0
                        #rtp.ts-refclk = &quot;private&quot;
                        rtp.session = &quot;~.*&quot;
                    }
                ]
                actions = {
                    create-stream = {
                        #sess.latency.msec = 100
                        #sess.ts-direct = false
                        #target.object = &quot;&quot;
                    }
                }
            }
        ]
    }
}
]</pre>
<p><b>Since</b></p>
<p>0.3.67</p>
