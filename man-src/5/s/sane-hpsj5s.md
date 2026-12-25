---
title: "sane-hpsj5s(5)"
name: "sane-hpsj5s"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-hpsj5s/"
description: "sane-hpsj5s – SANE backend for HP ScanJet 5S sheet-fed scanner"
---

<p>sane-hpsj5s – SANE backend for HP ScanJet 5S sheet-fed scanner</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-hpsj5s</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to a parallel port Hewlett-Packard ScanJet 5S scanner.</p>
<p>IMPORTANT: this is alpha code. Don't expect this to work correctly. Many functions are missing, others contain errors. In some cases, your computer might even hang. It cannot be excluded (although I consider it extremely improbable) that your scanner will be damaged.</p>
<p>LIMITATIONS: For now this backend works only on Linux. This limitation is due to dependence on the <b><a href="/docs/linux/man/3-libieee1284/">libieee1284</a></b>(3) library. If your system supports <b><a href="/docs/linux/man/3-libieee1284/">libieee1284</a></b>(3) too, this backend should work. If you ported <b><a href="/docs/linux/man/3-libieee1284/">libieee1284</a></b>(3) for your platform, please let me know. Your system should support <b>EPP</b> (or <b>EPP+ECP</b>) mode to operate this scanner. Future versions will support ECP and SPP (Nibble and Byte) modes also. It's planned to support scanners not only at daisy-chain position 0, but anywhere. Support for multiple scanners could be implemented too.</p>
<p>Current version implements only gray scale scanning. True Color and B/W modes are not supported for now.</p>
<p>That said, TESTERS ARE WELCOME. Send your bug reports and comments to Max Vorobiev &lt;<i>pcwizard@yandex.ru</i>&gt;.</p> <h2>DEVICE NAMES</h2>
<p>This backend expects device names of the form:</p>

<p><i>special</i></p>
<p>Where <i>special</i> is the parallel port name in form, <b><a href="/docs/linux/man/3-libieee1284/">libieee1284</a></b>(3) expects. It seems to be system dependent. Under Linux it's parport0, parport1, etc.</p> <h2>CONFIGURATION</h2>
<p>The contents of the <i>hpsj5s.conf</i> file is a list of parport names that correspond to HP ScanJet 5S scanners. Empty lines and lines starting with a hash mark (#) are ignored. Only one device name can be listed in <i>hpsj5s.conf</i> for this moment. Future versions will support daisy chain selection.</p>
 <h2>TIPS</h2>
<p>It seems that HP ScanJet 5S scanner uses software noise correction. This feature, along with gamma correction and calibration, are not implemented for now. They will be handled in future versions. Native resolution for this scanner is 300 DPI. Other modes may present aliasing artifacts.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/hpsj5s.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hpsj5s.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hpsj5s.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_HPSJ5S</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/3-libieee1284/">libieee1284</a></b>(3) <br/> <i>http://hpsj5s.sourceforge.net</i> <br/> <i>http://cyberelk.net/tim/libieee1284</i></p> <h2>AUTHOR</h2>
<p>Max Vorobiev <br/> Man page mostly based on <i>canon.man</i>.</p>
