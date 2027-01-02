---
title: "canfdtest(1)"
name: "canfdtest"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canfdtest/"
description: "canfdtest – manual page for canfdtest 2023.03-1build1"
---

<p>canfdtest – manual page for canfdtest 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>canfdtest [options] &lt;can-interface&gt;</code></pre><h2>DESCRIPTION</h2>
<p>canfdtest - Full-duplex test program (DUT and host part).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>(enable CAN FD Bit Rate Switch)</dd> 
<dt><b>-d</b></dt> 
<dd>(use CAN FD frames instead of classic CAN)</dd> 
<dt><b>-e</b></dt> 
<dd>(use 29-bit extended frame format instead of classic 11-bit one)</dd>
</dl>
<p><b>-f</b> COUNT (number of frames in flight, default: 50)</p>
<dl> 
<dt><b>-g</b></dt> 
<dd>(generate messages)</dd> 
<dt><b>-i</b> ID</dt> 
<dd>(CAN ID to use for frames to DUT (ping), default 77)</dd>
</dl>
<p><b>-l</b> COUNT (test loop count)</p>
<dl> 
<dt><b>-o</b> ID</dt> 
<dd>(CAN ID to use for frames to host (pong), default 78)</dd> 
<dt><b>-s</b> SIZE</dt> 
<dd>(frame payload size in bytes)</dd> 
<dt><b>-v</b></dt> 
<dd>(low verbosity)</dd> 
<dt><b>-vv</b></dt> 
<dd>(high verbosity)</dd> 
<dt><b>-x</b></dt> 
<dd>(ignore other frames on bus)</dd>
</dl>
<p>With the option '-g' CAN messages are generated and checked on &lt;can-interface&gt;, otherwise all messages received on the &lt;can-interface&gt; are sent back incrementing the CAN id and all data bytes. The program can be aborted with ^C.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>on DUT:</dd>
</dl>
<p>canfdtest -v can0</p>
<dl> 
 
<dd>on Host:</dd>
</dl>
<p>canfdtest -g -v can2</p>
