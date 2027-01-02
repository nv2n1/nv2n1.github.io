---
title: "can-calc-bit-timing(1)"
name: "can-calc-bit-timing"
section: "1"
letter: "c"
url: "/docs/linux/man/1-can-calc-bit-timing/"
description: "can-calc-bit-timing – manual page for can-calc-bit-timing 2023.03-1build1"
---

<p>can-calc-bit-timing – manual page for can-calc-bit-timing 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>can-calc-bit-timing [options] [&lt;CAN-contoller-name&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>can-calc-bit-timing - calculate CAN bit timing parameters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-q</b></dt> 
<dd>don't print header line</dd> 
<dt><b>-l</b></dt> 
<dd>list all support CAN controller names</dd> 
<dt><b>-b</b> &lt;bitrate&gt;</dt> 
<dd>arbitration bit-rate in bits/sec</dd> 
<dt><b>-d</b> &lt;bitrate&gt;</dt> 
<dd>data bit-rate in bits/sec</dd> 
<dt><b>-s</b> &lt;samp_pt&gt;</dt> 
<dd>sample-point in one-tenth of a percent or 0 for CIA recommended sample points</dd> 
<dt><b>-c</b> &lt;clock&gt;</dt> 
<dd>real CAN system clock in Hz</dd> 
<dt><b>--alg</b> &lt;alg&gt;</dt> 
<dd>choose specified algorithm for bit-timing calculation</dd>
</dl>
<p>Or supply low level bit timing parameters to decode them:</p>
<dl> 
<dt><b>--prop-seg</b></dt> 
<dd>Propagation segment in TQs</dd> 
<dt><b>--phase-seg1</b></dt> 
<dd>Phase buffer segment 1 in TQs</dd> 
<dt><b>--phase-seg2</b></dt> 
<dd>Phase buffer segment 2 in TQs</dd> 
<dt><b>--sjw</b></dt> 
<dd>Synchronisation jump width in TQs</dd> 
<dt><b>--brp</b></dt> 
<dd>Bit-rate prescaler</dd> 
<dt><b>--tseg1</b></dt> 
<dd>Time segment 1 = prop-seg + phase-seg1</dd> 
<dt><b>--tseg2</b></dt> 
<dd>Time segment 2 = phase_seg2</dd>
</dl>
