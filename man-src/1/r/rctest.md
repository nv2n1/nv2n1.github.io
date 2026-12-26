---

title: "rctest(1)"
name: "rctest"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rctest/"
description: "rctest – RFCOMM testing"
---

<p>rctest - RFCOMM testing</p> <h2>SYNOPSIS</h2>
<pre><code>rctest &lt;MODE&gt; [OPTIONS]
  [bdaddr]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-rctest/">rctest</a>(1)</b> is used to test RFCOMM communications on the BlueZ stack</p> <h2>MODES</h2> <dl> 
<dt><b>-r</b></dt> 
<dd>listen and receive</dd> 
<dt><b>-w</b></dt> 
<dd>listen and send</dd> 
<dt><b>-d</b></dt> 
<dd>listen and dump incoming data</dd> 
<dt><b>-s</b></dt> 
<dd>connect and send</dd> 
<dt><b>-u</b></dt> 
<dd>connect and receive</dd> 
<dt><b>-n</b></dt> 
<dd>connect and be silent</dd> 
<dt><b>-c</b></dt> 
<dd>connect, disconnect, connect, ...</dd> 
<dt><b>-m</b></dt> 
<dd>multiple connects</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-b</b><i> bytes</i></dt> 
<dd>send/receive bytes</dd> 
<dt><b>-i</b><i> device</i></dt> 
<dd>select the specified device</dd> 
<dt><b>-P</b><i> channel</i></dt> 
<dd>select the specified channel</dd> 
<dt><b>-U</b><i> uuid</i></dt> 
<dd>select the specified uuid</dd> 
<dt><b>-L</b><i> seconds</i></dt> 
<dd>enable SO_LINGER options for seconds</dd> 
<dt><b>-W</b><i> seconds</i></dt> 
<dd>enable deferred setup for seconds</dd> 
<dt><b>-B</b><i> filename</i></dt> 
<dd>use data packets from filename</dd> 
<dt><b>-N</b><i> num</i></dt> 
<dd>send num frames</dd> 
<dt><b>-C</b><i> num</i></dt> 
<dd>send num frames before delay (default: 1)</dd> 
<dt><b>-D</b><i> milliseconds</i></dt> 
<dd>delay milliseconds after sending num frames (default: 0)</dd> 
<dt><b>-A</b></dt> 
<dd>request authentication</dd> 
<dt><b>-E</b></dt> 
<dd>request encryption</dd> 
<dt><b>-S</b></dt> 
<dd>secure connection</dd> 
<dt><b>-M</b></dt> 
<dd>become central</dd> 
<dt><b>-T</b></dt> 
<dd>enable timestamps</dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Maxim Krasnyansky &lt;maxk@qualcomm.com&gt;, Marcel Holtmann &lt;marcel@holtmann.org&gt;, Filippo Giunchedi &lt;filippo@debian.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
