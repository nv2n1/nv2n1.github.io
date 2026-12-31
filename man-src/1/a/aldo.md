---

title: "aldo(1)"
name: "aldo"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aldo/"
description: "aldo – A fully console morse code trainer written in ISO C++."
---

<p>aldo – A fully console morse code trainer written in ISO C++.</p>
 <h2>SYNOPSIS</h2>
<pre><code>aldo</code></pre><h2>DESCRIPTION</h2>
<p><b>Aldo</b> is developed from scratch in ISO C++ using GNU C++ Standard Library and libao (www.xiph.org/ao). <br/> It is a morse code learning tool which provides four type of training methods: <br/>
</p>
<dl> 
<dt><b>Blocks</b></dt> 
<dd>Identify blocks of random characters played in morse code.</dd> 
<dt><b>Koch</b></dt> 
<dd>Two morse characters will be played at full speed (20wpm) <br/> until you'll be able to identify at least 90 percent of them. <br/> After that, one more character will be added, and so on.</dd> 
<dt><b>File</b></dt> 
<dd>Identify played characters generated from a file.</dd> 
<dt><b>Callsign</b></dt> 
<dd>Identify random callsigns played in morse code.</dd>
</dl> <h2>NOTES</h2>
<p>The &quot;Device&quot; option under the keyer depends on the particular driver. The &quot;default&quot; setting picks the default sound device. This option may be used to pick a different soundcard than the default one.</p>
<p>For alsa, it is &quot;hw:&lt;card&gt;,&lt;device&gt;&quot;, where the card and device number are the particular hardware devices. The default is generally &quot;hw:0.0&quot;. Generally 0 is the first card, 1 is the second, etc. Some sound cards may have multiple output devices, the device picks the particular one.</p>
<p>For oss, sun, and aixs, it is the device name, like /dev/dsp.</p>
<p>For esd, it is the host name, like &quot;whizbang.com:555&quot;.</p>
<p>It is not used on any other drivers.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Giuseppe Martino &lt;denever@users.sf.net&gt;, for the Debian project (but may be used by others).</p>
