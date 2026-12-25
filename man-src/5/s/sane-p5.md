---
title: "sane-p5(5)"
name: "sane-p5"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-p5/"
description: "sane-p5 – SANE backend for the Primax PagePartner"
---

<p>sane-p5 – SANE backend for the Primax PagePartner</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-p5</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the Primax PagePartner parallel port sheet fed scanner.</p>
<p>This backend handles 100, 150, 200, 300 and 600 dpi scan resolutions, in color and gray modes. The 600 dpi is actually 300x600 with lines enlarged to match the vertical resolution.</p>
<p><b>EPP/ECP MODES ONLY</b> The current version of the backend uses only EPP or ECP mode to communicate with the scanner. It is recommended that you set your parallel port to EPP in BIOS with the current version of this backend. ECPEPP will only work if you use a 2.4 or 2.6 kernel with ppdev character device support.</p> <h2>DEVICE NAMES</h2>
<p>This backend expects device names of the form:</p>

<p><i>port value</i></p>
<p>Where <b>value</b> is:</p>
 <dl> 
<dt>auto</dt> 
<dd>autodetect all parallel ports and probe them for scanner</dd> 
<dt>/dev/parport0</dt> 
<dd>uses linux ppdev device, depending on the number of available parallel port, you have to use /dev/parport1, /dev/parport2, ...</dd>
</dl> <p>You can rename any device using the</p>

<p><br/>
<i>option name my_name</i></p>
<p>option. This option apply to the last port option.</p>
 <h2>CONFIGURATION</h2>
<p>Please make sure to edit <i>dll.conf</i> <b>before</b> you use the backend, since this backend isn't enabled by default.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/p5.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-p5.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-p5.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_P5</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 255 requests all debug output to be printed. Smaller levels reduce verbosity.  </dd>
</dl>
 <pre>level   debug output
------- ------------------------------
 0       critical errors
 1       errors
 2       warnings &amp; minor errors
 4       information messages
 8       start/stop of functions
 16      tracing messages
 32      I/O functions
 64      I/O functions with traces
 128     scanned/calibration data</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-net/">sane-net</a></b>(5), <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Stéphane Voltz &lt;<i>stef.dev@free.fr</i>&gt;</p>
 <h2>CREDITS</h2>
<p>Support for the Prima PagePartner has been made possible thank to an hardware donation by Sébastien Lange.</p>
 <h2>BUG REPORTS</h2>
<p>If something doesn't work mail sane-devel@alioth-lists.debian.net or submit an issue via <i>https://gitlab.com/sane-project/backends/issues/new</i> with a label of backend/p5. Please give as much information as you can.</p>

<dl> 
<dt><i>SANE version</i></dt> 
<dd>run &quot;scanimage -V&quot; to determine this</dd> 
<dt><i>the backend version and your scanner hardware</i></dt> 
<dd>run <i>SANE_DEBUG_P5=255 scanimage -L 2&gt;log</i> as root. If you don't get any output from the p5 backend, make sure a line &quot;p5&quot; is included into your <i>/etc/sane.d/dll.conf</i>. If your scanner isn't detected, make sure you've defined the right port address, or the correct device in your <i>p5.conf</i> file.</dd> 
<dt><i>the name of your scanner/vendor</i></dt> 
<dd>also a worthy information. Please also include the optical resolution and lamp type of your scanner, both can be found in the manual of your scanner.</dd> 
<dt><i>any further comments</i></dt> 
<dd>if you have comments about the documentation (what could be done better), or you think I should know something, please include it.</dd>
</dl>
