---
title: "pcap2mjr(1)"
name: "pcap2mjr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcap2mjr/"
description: "pcap2mjr – Helper tool to convert a pcap dump to a Janus recording."
---

<p>pcap2mjr – Helper tool to convert a pcap dump to a Janus recording.</p> <h2>SYNOPSIS</h2>
<pre><code>pcap2mjr [options] source.pcap destination.mjr</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap2mjr</b> is a simple utility that allows you take .pcap network captures, extract a specific RTP session via its SSRC, and convert it to an .mjr Janus recording instead. Its main purpose is helping convert .pcap captures to media files, or make it easier to replay them via Janus.</p>
<dl> 
<dt>The tool requires a path to the .pcap file to read, and a path to the target .pcap file; besides, it needs info on the codec and the SSRC to filter. Notice that if the tool can't detect any RTP packet with that SSRC, it will result in an error: if you want the tool to autodetect an RTP stream, pass 0.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-c</b>, <b>--codec=<i>codec</i></b></dt> 
<dd>Codec the recording will contain (e.g., opus, vp8, etc.)</dd> 
<dt><b>-s</b>, <b>--ssrc=<i>SSRC</i></b><i>(numeric)</i></dt> 
<dd>SSRC of the packets in the pcap file to save (pass 0 to autodetected)</dd> 
<dt><b>-w</b>, <b>--warnings</b></dt> 
<dd>Show warnings for skipped packets (e.g., not RTP or wrong SSRC)</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>pcap2mjr -c opus -s 12345678 rec1234.pcap rec1234.mjr</b> - Read all RTP packets with SSRC 12345678 from the provided .pcap file, and save them to a new .mjr file as an Opus recording</p> <h2>BUGS</h2>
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
