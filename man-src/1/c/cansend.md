---
title: "cansend(1)"
name: "cansend"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cansend/"
description: "cansend – manual page for cansend 2023.03-1build1"
---

<p>cansend – manual page for cansend 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>cansend &lt;device&gt; &lt;can_frame&gt;.</code></pre><h2>DESCRIPTION</h2>
<p>./cansend - send CAN-frames via CAN_RAW sockets.</p> <h3>&lt;can_frame&gt;:</h3>
<dl> 
<dt>&lt;can_id&gt;#{data}</dt> 
<dd>for Classical CAN 2.0 data frames</dd> 
<dt>&lt;can_id&gt;#R{len}</dt> 
<dd>for Classical CAN 2.0 data frames</dd> 
<dt>&lt;can_id&gt;#{data}_{dlc}</dt> 
<dd>for Classical CAN 2.0 data frames</dd> 
<dt>&lt;can_id&gt;#R{len}_{dlc}</dt> 
<dd>for Classical CAN 2.0 data frames</dd> 
<dt>&lt;can_id&gt;##&lt;flags&gt;{data}</dt> 
<dd>for CAN FD frames</dd>
</dl> <h3>&lt;can_id&gt;:</h3>
<dl> 
 
<dd>3 (SFF) or 8 (EFF) hex chars</dd>
</dl> <h3>{data}:</h3>
<dl> 
 
<dd>0..8 (0..64 CAN FD) ASCII hex-values (optionally separated by '.')</dd>
</dl> <h3>{len}:</h3>
<dl> 
 
<dd>an optional 0..8 value as RTR frames can contain a valid dlc field</dd>
</dl> <h3>_{dlc}:</h3>
<dl> 
 
<dd>an optional 9..F data length code value when payload length is 8</dd>
</dl> <h3>&lt;flags&gt;:</h3>
<dl> 
 
<dd>a single ASCII Hex value (0 .. F) which defines canfd_frame.flags</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>5A1#11.2233.44556677.88 / 123#DEADBEEF / 5AA# / 123##1 / 213##311223344 / 1F334455#1122334455667788_B / 123#R / 00000123#R3 / 333#R8_E</dd>
</dl>
