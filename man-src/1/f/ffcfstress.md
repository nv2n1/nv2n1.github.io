---

title: "ffcfstress(1)"
name: "ffcfstress"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffcfstress/"
description: "ffcfstress – constant force stress test for force-feedback devices"
---

<p>ffcfstress – constant force stress test for force-feedback devices</p> <h2>SYNOPSIS</h2>
<pre><code>ffcfstress [-d &lt;device&gt;] [-u &lt;update rate&gt;] [-f &lt;frequency&gt;] [-a &lt;amplitude&gt;] [-s &lt;strength&gt;] [-x &lt;axis&gt;] [-A] [-o]</code></pre><h2>DESCRIPTION</h2>
<p>ffcfstress stress tests constant non-enveloped forces on a force feedback device. It simulates a moving spring force by applying a frequently updated constant force effect.</p>
<p><b>Beware, the stress test may damage your device!</b></p> <h2>OPTIONS</h2>
<p>At least one option is required.</p>
<dl> 
<dt><b>-d</b> &lt;<i>device</i>&gt;</dt> 
<dd>The device to test (by default <i>/dev/input/event0</i>).</dd> 
<dt><b>-u</b> &lt;<i>update rate</i>&gt;</dt> 
<dd>The update rate in Hz (25 by default).</dd> 
<dt><b>-f</b> &lt;<i>frequency</i>&gt;</dt> 
<dd>The spring center motion frequency in Hz (0.1 by default).</dd> 
<dt><b>-a</b> &lt;<i>amplitude</i>&gt;</dt> 
<dd>The spring center motion amplitude, between 0.0 and 1.0 (1.0 by default).</dd> 
<dt><b>-s</b> &lt;<i>strength</i>&gt;</dt> 
<dd>The spring strength factor (1.0 by default).</dd> 
<dt><b>-x</b> &lt;<i>axis</i>&gt;</dt> 
<dd>absolute axis to test (default: 0) <br/> [0 = X, 1 = Y, 2 = Z, 3 = RX, 4 = RY, 5 = RZ, 6 = WHEEL]</dd> 
<dt><b>-A</b></dt> 
<dd>switch off auto-centering</dd> 
<dt><b>-o</b></dt> 
<dd>Dummy option, useful when all defaults should be used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffmvforce/">ffmvforce</a></b>(1), <b><a href="/docs/linux/man/1-fftest/">fftest</a></b>(1), <b><a href="/docs/linux/man/1-jstest/">jstest</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>ffcfstress</b> was written by Oliver Hamann.</p>
<p>This manual page was written by Stephen Kitt &lt;steve@sk2.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>ffcfstress</b> dated February 15, 2002.</p>
