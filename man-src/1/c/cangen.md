---
title: "cangen(1)"
name: "cangen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cangen/"
description: "cangen – manual page for cangen 2023.03-1build1"
---

<p>cangen – manual page for cangen 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>cangen [options] &lt;CAN interface&gt;</code></pre><h2>DESCRIPTION</h2>
<p>cangen - CAN frames generator.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b> &lt;ms&gt;</dt> 
<dd>(gap in milli seconds - default: 200 ms)</dd> 
<dt><b>-a</b></dt> 
<dd>(use absolute time for gap)</dd> 
<dt><b>-t</b></dt> 
<dd>(use SO_TXTIME)</dd> 
<dt><b>--start</b> &lt;ns&gt;</dt> 
<dd>(start time (UTC nanoseconds))</dd> 
<dt><b>--mark</b> &lt;id&gt;</dt> 
<dd>(set SO_MARK to &lt;id&gt;, default 1)</dd> 
<dt><b>-e</b></dt> 
<dd>(generate extended frame mode (EFF) CAN frames)</dd> 
<dt><b>-f</b></dt> 
<dd>(generate CAN FD CAN frames)</dd> 
<dt><b>-b</b></dt> 
<dd>(generate CAN FD CAN frames with bitrate switch (BRS))</dd> 
<dt><b>-E</b></dt> 
<dd>(generate CAN FD CAN frames with error state (ESI))</dd> 
<dt><b>-R</b></dt> 
<dd>(generate RTR frames)</dd> 
<dt><b>-8</b></dt> 
<dd>(allow DLC values greater then 8 for Classic CAN frames)</dd> 
<dt><b>-m</b></dt> 
<dd>(mix <b>-e</b> <b>-f</b> <b>-b</b> <b>-E</b> <b>-R</b> frames)</dd> 
<dt><b>-I</b> &lt;mode&gt;</dt> 
<dd>(CAN ID generation mode - see below)</dd> 
<dt><b>-L</b> &lt;mode&gt;</dt> 
<dd>(CAN data length code (dlc) generation mode - see below)</dd> 
<dt><b>-D</b> &lt;mode&gt;</dt> 
<dd>(CAN data (payload) generation mode - see below)</dd> 
<dt><b>-p</b> &lt;timeout&gt;</dt> 
<dd>(poll on <b>-ENOBUFS</b> to write frames with &lt;timeout&gt; ms)</dd> 
<dt><b>-n</b> &lt;count&gt;</dt> 
<dd>(terminate after &lt;count&gt; CAN frames - default infinite)</dd> 
<dt><b>-i</b></dt> 
<dd>(ignore <b>-ENOBUFS</b> return values on write() syscalls)</dd> 
<dt><b>-x</b></dt> 
<dd>(disable local loopback of generated CAN frames)</dd> 
<dt><b>-c</b> &lt;count&gt;</dt> 
<dd>(number of messages to send in burst, default 1)</dd> 
<dt><b>-v</b></dt> 
<dd>(increment verbose level for printing sent CAN frames)</dd>
</dl> <h3>Generation modes:</h3>
<dl> 
<dt>'r'</dt> 
<dd>=&gt; random values (default)</dd> 
<dt>'e'</dt> 
<dd>=&gt; random values, even ID</dd> 
<dt>'o'</dt> 
<dd>=&gt; random values, odd ID</dd> 
<dt>'i'</dt> 
<dd>=&gt; increment values</dd>
<dd>&lt;value&gt; =&gt; fixed value (in hexadecimal for <b>-I</b> and <b>-D</b>)</dd> 
 
<dd>=&gt; nibbles written as 'x' are randomized (only <b>-D</b>)</dd></dl>
<p>The gap value (in milliseconds) may have decimal places, e.g. '-g 4.73' When incrementing the CAN data the data length code minimum is set to 1. CAN IDs and data content are given and expected in hexadecimal values.</p> <h2>EXAMPLES</h2>
<p>cangen vcan0 -g 4 -I 42A -L 1 -D i -v -v</p>
<dl> 
 
<dd>(fixed CAN ID and length, inc. data)</dd>
</dl>
<p>cangen vcan0 -e -L i -v -v -v</p>
<dl> 
 
<dd>(generate EFF frames, incr. length)</dd>
</dl>
<p>cangen vcan0 -D 11223344DEADBEEF -L 8</p>
<dl> 
 
<dd>(fixed CAN data payload and length)</dd>
</dl>
<p>cangen vcan0 -D 11xx3344DEADBEEF -L 8</p>
<dl> 
 
<dd>(fixed CAN data payload where 2. byte is randomized, fixed length)</dd>
</dl>
<p>cangen vcan0 -I 555 -D CCCCCCCCCCCCCCCC -L 8 -g 3.75</p>
<dl> 
 
<dd>(generate a fix busload without bit-stuffing effects)</dd>
</dl>
<p>cangen vcan0 -g 0 -i -x</p>
<dl> 
 
<dd>(full load test ignoring -ENOBUFS)</dd>
</dl>
<p>cangen vcan0 -g 0 -p 10 -x</p>
<dl> 
 
<dd>(full load test with polling, 10ms timeout)</dd>
</dl>
<p>cangen vcan0</p>
<dl> 
 
<dd>(my favourite default :)</dd>
</dl>
