---

title: "l2ping(1)"
name: "l2ping"
section: "1"
letter: "l"
url: "/docs/linux/man/1-l2ping/"
description: "l2ping – Send L2CAP echo request and receive answer"
---

<p>l2ping - Send L2CAP echo request and receive answer</p> <h2>SYNOPSIS</h2>
<pre><code>l2ping [OPTIONS] bd_addr</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-l2ping/">l2ping</a>(1)</b> sends a L2CAP echo request to the Bluetooth MAC address bd_addr given in dotted hex notation.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-i</b><i> &lt;hciX&gt;</i></dt> 
<dd>The command is applied to device <i>hciX</i>, which must be the name of an installed Bluetooth device (X = 0, 1, 2, ...) If not specified, the command will be sent to the first available Bluetooth device.</dd> 
<dt><b>-s</b><i> size</i></dt> 
<dd>The size of the data packets to be sent.</dd> 
<dt><b>-c</b><i> count</i></dt> 
<dd>Send count number of packets then exit.</dd> 
<dt><b>-t</b><i> timeout</i></dt> 
<dd>Wait timeout seconds for the response.</dd> 
<dt><b>-d</b><i> delay</i></dt> 
<dd>Wait delay seconds between pings.</dd> 
<dt><b>-f</b></dt> 
<dd>Kind of flood ping. Use with care! It reduces the delay time between packets to 0.</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse ping (gnip?). Send echo response instead of echo request.</dd> 
<dt><b>-v</b></dt> 
<dd>Verify response payload is identical to request payload. It is not required for remote stacks to return the request payload, but most stacks do (including Bluez).</dd>
</dl><dl> 
<dt><b>bd_addr</b></dt> 
<dd>The Bluetooth MAC address to be pinged in dotted hex notation like <b>01:02:03:ab:cd:ef</b> or <b>01:EF:cd:aB:02:03</b></dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Maxim Krasnyansky &lt;maxk@qualcomm.com&gt;, Marcel Holtmann &lt;marcel@holtmann.org&gt;, Nils Faerber &lt;nils@kernelconcepts.de&gt;, Adam Laurie &lt;adam@algroup.co.uk&gt;.</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
