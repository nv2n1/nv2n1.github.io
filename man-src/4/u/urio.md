---
title: "urio(4)"
name: "urio"
section: "4"
letter: "u"
url: "/docs/linux/man/4-urio/"
description: "urio – USB driver for the Rio MP3 players"
---

<p><code>urio</code> – USB driver for the Rio MP3 players</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device urio</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>urio_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>urio</code> driver provides support for Rio MP3 players from Diamond MultiMedia which attaches to the USB port. The <code>urio</code> device must be configured in the kernel, along with <i>usb</i> and one of the <i>uhci</i> or <i>ohci</i> controllers.</p>
<p>Subsequently, the /dev/urio0 device can be used by the Rio userland applications.</p> <h2>HARDWARE</h2>
<p>The following devices are supported by the <code>urio</code> driver:</p>

<ul> <li>Diamond MultiMedia Rio 500</li> <li>Diamond MultiMedia Rio 600</li> <li>Diamond MultiMedia Rio 800</li>
</ul> <h2>FILES</h2>
<dl> 
<dt>/dev/urio0</dt> 
<dd>blocking device node</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following line in the kernel configuration file adds the <code>urio</code> driver to the kernel:</p>
<p><code>device urio</code></p>
<p>To download a song over the USB connection into the Rio using the rio_add_song(1) utility (see the SEE ALSO section):</p>
<p><code>rio_add_song /usr/local/MP3/TracyChapman/02-Fast-Car.mp3</code></p> <h2>SEE ALSO</h2>
<p>ohci(4), uhci(4), usb(4)</p>
<p><cite>The Rio 500 SourceForge Project Web Page, <a href="http://rio500.sourceforge.net/">http://rio500.sourceforge.net/</a>.</cite></p>
<p>The Rio500 tools from SourceForge are the actual userland tools used to download, format or rename songs on players. When compiling these tools, the following pre-build configuration command will ensure that rio_usb.h is available in the include path and that the device used is /dev/urio0:</p> <pre>CFLAGS=&quot;-I/usr/include/dev/usb&quot; ./configure \
    --with-devicepath='/dev' --with-deviceentry='urio0'</pre> <h2>AUTHORS</h2>
<p>The <code>urio</code> driver was written by Iwasa Kazmi &lt;<a href="mailto:kzmi@ca2.so-net.ne.jp">kzmi@ca2.so-net.ne.jp</a>&gt; for FreeBSD.</p>
<p>This manual page was written by Dirk-Willem van Gulik &lt;<a href="mailto:dirkx@webweaving.org">dirkx@webweaving.org</a>&gt;.</p>
