---
title: "gpm-microtouch-setup(8)"
name: "gpm-microtouch-setup"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gpm-microtouch-setup/"
description: "gpm-microtouch-setup – Calibration program for Microtouch screens"
---

<p>gpm-microtouch-setup – Calibration program for Microtouch screens</p>
 <h2>SYNOPSIS</h2>
<pre><code>gpm-microtouch-setup</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gpm-microtouch-setup</b> command.</p>
<p>This program calibrates Microtouch screens for use with <b><a href="/docs/linux/man/8-gpm/">gpm</a></b>(8).</p>
<p>The <b><a href="/docs/linux/man/8-gpm/">gpm</a></b>(8) daemon must already be running in order to run the program to work flawlessly, as the program stops and restarts <b><a href="/docs/linux/man/8-gpm/">gpm</a></b>(8) internally (it depends on <b><a href="/docs/linux/man/8-gpm/">gpm</a></b>(8) for correct serial port initialization). <b>microtouch-setup</b> uses <i>/dev/mouse</i> to access the serial port, so <i>/dev/mouse</i> should point to a &quot;ttyS&quot; device.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpm/">gpm</a></b>(8)</p>
<dl> 
<dt><b>/usr/share/doc/gpm/README.microtouch</b></dt> 
<dd>includes some information about the setup of a Microtouch screen with <b><a href="/docs/linux/man/8-gpm/">gpm</a></b>(8).  </dd>
</dl> <h2>AUTHOR</h2>
<p>Unknown.</p>
<p>This manual page was written by Francois Wendling &lt;frwendling@free.fr&gt; for the Debian GNU/Linux system (but may be used by others).</p>
