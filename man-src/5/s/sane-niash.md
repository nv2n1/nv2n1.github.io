---
title: "sane-niash(5)"
name: "sane-niash"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-niash/"
description: "sane-niash – SANE backend for scanners based on the NIASH chipset"
---

<p>sane-niash – SANE backend for scanners based on the NIASH chipset</p>
 <h2>DESCRIPTION</h2>
<p>The <b>sane-niash</b> implements a SANE (Scanner Access Now Easy) backend that provides access to NIASH chipset based scanners. This backend will try to support the following models:</p>

<pre>MANUFACTURER:    MODEL:          USB ID:
---------------  ----------------  ---------
Agfa             Snapscan Touch    06BD-0100 (1)(a)
Trust            Office Scan 19200 047B-1000 (1)(a)
Hewlett-Packard  Scanjet 3300c     03F0-0205 (1)(a)(b)
Hewlett-Packard  Scanjet 3400c     03F0-0405 (2)(b)
Hewlett-Packard  Scanjet 4300c     03F0-0305 (2)(a)
Silitek          ScanJet 4300c     047B-1002 (2)(b)</pre>
<p>ASIC: (1) - NIASH00012/00013/00014 / (2) - NIASH00019 <br/> ANALOG FRONT-END: (a) - ESIC ES8100QA / (b) - WM8143-12</p>
 <h2>CONFIGURATION</h2>
<p>The <i>niash.conf</i> file is meant for future configuration options. Empty lines and lines starting with a hash mark (#) are ignored. Currently no configuration options exist.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-niash.a</i></dt> 
<dd>The static library implementing this backend.  </dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-niash.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>CAVEATS</h2>
<p>If you use a <br/> Hewlett-Packard Scanjet 3400c or <br/> Hewlett-Packard Scanjet 4300c <br/> together with Linux kernel <b>2.6</b>, kernel version <b>2.6.8</b> or newer is necessary.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_NIASH</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: export SANE_DEBUG_NIASH=255</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) <br/> <i>http://www.sourceforge.net/projects/hp3300backend</i></p> <h2>AUTHOR</h2>
<p>Bertrik Sikken &lt;<i>bertrik@zonnet.nl</i>&gt;</p>
