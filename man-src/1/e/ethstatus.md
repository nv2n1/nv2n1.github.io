---

title: "ethstatus(1)"
name: "ethstatus"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ethstatus/"
description: "ethstatus – Console-based ethernet statistics monitor"
---

<p>ethstatus – Console-based ethernet statistics monitor</p> <h2>SYNOPSIS</h2>
<pre><code>ethstatus [ -h ] [ -i interface ] [ -v videomode ] [ -S bps[k|m|g] ] [ -s speed ] (backward compatibility)</code></pre><h2>DESCRIPTION</h2>
<p><b>ethstatus</b> is a console-based monitoring utility for displaying statistical data of the ethernet interface on a quantity basis.</p> <h2>OPTIONS</h2>
<p>The following options can be provided:</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Specify the ethernet interface which shall be monitored. Default is 'eth0'.</dd> 
<dt><b>-v</b></dt> 
<dd>Set the video mode used by curses. Possible choices are 'vga' (the default) and 'mono' (useful for black-and-white monitors).</dd> 
<dt><b>-S</b></dt> 
<dd>Set the maximum network speed in bits per second. ethstatus knows about the kilo (k), mega (m) and giga (g) modifiers. So you can specify the speed as e.g. 64k or 100m or 1g.</dd> 
<dt><b>-s</b></dt> 
<dd>Set the maximum network speed. Possible values are '10' (=10 Mbps), ´100' (=100 Mbps), '64' (=64 kbps), '128' (=128 kbps), 256 (=256 kbps), ´768' (=768 kbps) or '1540' (=1540 kbps). This option is provided for backward compatibility to prior versions of ethstatus. Please use the -S parameter instead.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original program was written by Gabriel Montenegro &lt;johnpetrucci@users.sourceforge.net&gt;. Bug fixes, code cleanup, different improvements and this manual page were provided by Christoph Haas &lt;email@christoph-haas.de&gt; for the Debian GNU/Linux system.</p>
