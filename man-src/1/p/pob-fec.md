---
title: "pob-fec(1)"
name: "pob-fec"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pob-fec/"
description: "pob-fec – receive FEC MP3 streams"
---

<p><b>pob-fec</b> - receive FEC MP3 streams</p> <h2>SYNOPSIS</h2>
<pre><code>pob-fec [ -s address ] [ -p port ] [ -b size ] [ -q ]</code></pre><h2>DESCRIPTION</h2>
<p><b>pob-fec</b> receives a FEC MP3 stream using a custom protocol. The streamed MP3 frames are first decomposed in autonomous data units (ADUs). These ADUs are grouped into ADU groups, which are encoded redundantly using a FEC method by Luigi Rizzo. For example, a group if 8 ADUs can be encoded into 16 packets. Any 8 received packets of these 16 packets is sufficient to recover the original 8 ADUs. The incoming MP3 stream is decoded, buffered and written to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-s address</dt> 
<dd>Specify the address to listen to (default 224.0.1.23). If the address is a multicast address, group membership is requested automatically.</dd> 
<dt>-p port</dt> 
<dd>Specify the port to listen to.</dd> 
<dt>-b size</dt> 
<dd>Specify the number of ADU groups that are hold in the buffer (default 16).</dd> 
<dt>-q</dt> 
<dd>Don't output any information on standard error.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pob-fec -s 224.0.1.24 -p 8989 | mpg123 -</dt> 
<dd>Receive the MP3 FEC stream sent to 224.0.1.24 on port 8989 and feed it into the MP3 decoder mpg123.</dd>
</dl> <h2>AUTHORS</h2>
<p>Manuel Odendahl &lt;manuel@bl0rg.net&gt;, Florian Wesch &lt;dividuum@bl0rg.net&gt;</p>
