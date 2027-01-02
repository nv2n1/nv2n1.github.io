---
title: "isotpdump(1)"
name: "isotpdump"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isotpdump/"
description: "isotpdump – manual page for isotpdump 2023.03-1build1"
---

<p>isotpdump – manual page for isotpdump 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>isotpdump [options] &lt;CAN interface&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> &lt;can_id&gt;</dt> 
<dd>(source can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-d</b> &lt;can_id&gt;</dt> 
<dd>(destination can_id. Use 8 digits for extended IDs)</dd> 
<dt><b>-x</b> &lt;addr&gt;</dt> 
<dd>(extended addressing mode. Use 'any' for all addresses)</dd> 
<dt><b>-X</b> &lt;addr&gt;</dt> 
<dd>(extended addressing mode (rx addr). Use 'any' for all)</dd> 
<dt><b>-c</b></dt> 
<dd>(color mode)</dd> 
<dt><b>-a</b></dt> 
<dd>(print data also in ASCII-chars)</dd> 
<dt><b>-t</b> &lt;type&gt;</dt> 
<dd>(timestamp: (a)bsolute/(d)elta/(z)ero/(A)bsolute w date)</dd> 
<dt><b>-u</b></dt> 
<dd>(print uds messages)</dd>
</dl>
<p>CAN IDs and addresses are given and expected in hexadecimal values.</p>
<p>UDS output contains a flag which provides information about the type of the message.</p> <h3>Flags:</h3>
<dl> 
<dt>[SRQ]</dt> 
<dd>= Service Request</dd> 
<dt>[PSR]</dt> 
<dd>= Positive Service Response</dd> 
<dt>[NRC]</dt> 
<dd>= Negative Response Code</dd> 
<dt>[???]</dt> 
<dd>= Unknown (not specified)</dd>
</dl>
