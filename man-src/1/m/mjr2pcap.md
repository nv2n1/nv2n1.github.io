---
title: "mjr2pcap(1)"
name: "mjr2pcap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mjr2pcap/"
description: "mjr2pcap – Helper tool to convert a Janus recordings to pcap format."
---

<p>mjr2pcap – Helper tool to convert a Janus recordings to pcap format.</p> <h2>SYNOPSIS</h2>
<pre><code>mjr2pcap source.mjr destination.pcap</code></pre><h2>DESCRIPTION</h2>
<p><b>mjr2pcap</b> is a simple utility that allows you to extract RTP packets from Janus recordings and save them to a .pcap file instead. Notice that network levels are simulated, and so are timestamps for when the packets have really been received, since that info is not stored in .mjr files. As such, its main purpose is helping analyze RTP packets, rather than investigate network issues.</p>
<dl> 
<dt>The tool requires two parameters: the path to the .mjr file to read, and a path to the target .pcap file. Notice that an attempt to process a non-RTP recording will result in an error.</dt> 

</dl> <h2>EXAMPLES</h2>
<p><b>mjr2pcap rec1234.mjr rec1234.pcap</b> - Convert the recording to pcap</p> <h2>BUGS</h2>
<dl> 
<dt>If you think you found a bug or want to contribute a feature, you can issue or a pull request on https://github.com/meetecho/janus-gateway/issues.</dt> 
 
<dt>Anyway, before doing that make sure you read the documentation at https://janus.conf.meetecho.com/docs/ and that it has not been discussed already at https://janus.discourse.group/. We only use Github for code issues, and <b>NOT</b> for configuration or usage issues: use the group for that.</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>https://github.com/meetecho/janus-gateway - Official repository</dt> 
 
<dt>https://janus.conf.meetecho.com - Demos and documentation</dt> 
 
<dt>https://janus.discourse.group/ - Community</dt> 
 
<dt>https://www.meetecho.com/blog/ - Tutorials and blog posts on Janus</dt> 

</dl> <h2>AUTHORS</h2>
<p>Lorenzo Miniero (lorenzo@meetecho.com)</p>
