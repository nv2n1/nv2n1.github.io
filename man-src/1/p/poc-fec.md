---
title: "poc-fec(1)"
name: "poc-fec"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poc-fec/"
description: "poc-fec – send FEC MP3 streams"
---

<p><b>poc-fec</b> - send FEC MP3 streams</p> <h2>SYNOPSIS</h2>
<pre><code>poc-fec [ -s address ] [ -p port ] [ -t ttl ] [ -q ] [ -k fec_k ] [ -n fec_n ] files...</code></pre><h2>DESCRIPTION</h2>
<p><b>poc-fec</b> is a streaming server sending mp3 data using a custom FEC protocol. The streamed MP3 frames are first decomposed in autonomous data units (ADUs). These ADUs are grouped into ADU groups, which are encoded redundantly using a FEC method by Luigi Rizzo. A group of k ADUs is encoded as n data packets. Any k of these n data packets is sufficient to recover the original k ADUs. It sends the <i>files</i> in the order given on the command-line. Use the filename <i>-</i> to stream from standard input. Normally, the FEC protocol is used to stream to multicast groups.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-s address</dt> 
<dd>Specify the address to send to (default 224.0.1.23).</dd> 
<dt>-p port</dt> 
<dd>Specify the port to send to (default 1500).</dd> 
<dt>-t ttl</dt> 
<dd>Specify the TTL parameter to be set on outgoing parameters (default 1).</dd> 
<dt>-q</dt> 
<dd>Don't output any information on standard error.</dd> 
<dt>-k fec_k</dt> 
<dd>Specify the number of ADUs that will be encoded as an ADU group (default 20).</dd> 
<dt>-n fec_n</dt> 
<dd>Specify the number of packets that the ADU groups will be encoded to (default 25). This number must be greater than the fec_k parameter.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>poc-fec -s 224.0.1.24 -p 8989 -t 2 -k 16 -n 32 bla.mp3</dt> 
<dd>Send the file <i>bla.mp3</i> using the RTP RFC fec protocol to the address 224.0.1.24 on port 8989, and set the TTL to 2. MP3 frames of bla.mp3 are converted to ADUs and grouped in ADU groups of 16 ADUs. These 16 ADUs are encoded into 32 packets and streamed. A client will have to receive at least 16 packets to recover the original ADUs.</dd>
</dl> <h2>AUTHORS</h2>
<p>Manuel Odendahl &lt;manuel@bl0rg.net&gt;, Florian Wesch &lt;dividuum@bl0rg.net&gt;</p>
