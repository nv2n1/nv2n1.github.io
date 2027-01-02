---
title: "genwqe_memcopy(1)"
name: "genwqe_memcopy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_memcopy/"
description: "genwqe_memcopy – IBM Hardware Accelerator Tool."
---

<p>genwqe_memcopy – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>genwqe_memcopy</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print usage information</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-C</b>, <b>--card</b> &lt;cardno&gt;</dt> 
<dd>use this card for operation</dd>
</dl>
<p><b>-A</b>, <b>--accelerator-type</b>=<i>GENWQE</i>|CAPI CAPI is only available for System p</p>
<p><b>-V</b>, <b>--version</b></p>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>quiece output</dd> 
<dt><b>-c</b>, <b>--count</b> &lt;number&gt;</dt> 
<dd>do multiple memcopies</dd> 
<dt><b>-l</b>, <b>--preload</b> &lt;number&gt;</dt> 
<dd>preload multiple ddcb's. (default 1, only for CAPI Card)</dd> 
<dt><b>-X</b>, <b>--cpu</b> &lt;cpu&gt;</dt> 
<dd>only run on this CPU</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>create debug data on failure</dd> 
<dt><b>-G</b>, <b>--use-sglist</b></dt> 
<dd>use the scatter gather list</dd> 
<dt><b>-n</b>, <b>--nonblocking</b></dt> 
<dd>use nonblcoking behavior</dd>
</dl>
<p><b>-p</b>, <b>--patternfile</b> &lt;filename&gt;]</p>
<dl> 
<dt><b>-s</b>, <b>--bufsize</b> &lt;bufsize&gt;</dt> 
<dd>default is 4KiB</dd> 
<dt><b>-i</b>, <b>--pgoffs_i</b> &lt;offs&gt;</dt> 
<dd>byte offset for input buffer</dd> 
<dt><b>-o</b>, <b>--pgoffs_o</b> &lt;offs&gt;</dt> 
<dd>byte offset for output buffer</dd>
</dl>
<p><b>-F</b>, <b>--force-compare</b> &lt;output_data.bin&gt;</p>
<dl> 
<dt><b>-t</b>, <b>--threads</b> &lt;num&gt;</dt> 
<dd>run &lt;num&gt; threads, default is 1</dd>
</dl>
<p><b>-Y</b>, <b>--inject-error</b> &lt;err&gt; IN:0x1, OUT:0x2, SIZE:0x4, DDCB:0x8</p>
<p>This utility sends memcopy DDCBs to the application chip unit. It can be used to check the cards health and/or to produce stress on the card to verify its correct function.</p> <h3>Example:</h3>
<dl> 
 
<dd>dd if=/dev/urandom bs=4096 count=1024 of=input_data.bin ./genwqe_memcopy <b>-C0</b> <b>-F</b> <b>-D</b> <b>--patternfile</b> input_data.bin output_data.bin echo $? diff input_data.bin output_data.bin echo $?</dd>
</dl>
