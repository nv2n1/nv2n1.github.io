---
title: "sane-umax_pp(5)"
name: "sane-umax_pp"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-umax_pp/"
description: "sane-umax_pp – SANE backend for Umax Astra parallel port flatbed scanners"
---

<p>sane-umax_pp – SANE backend for Umax Astra parallel port flatbed scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-umax_pp</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to Umax parallel port flatbed scanners. The following scanners work with this backend:</p>

<p>Model:
<br/>
--------------------
<br/>
Astra 610P
<br/>
Astra 1220P
<br/>
HP3200C
<br/>
Astra 1600P
<br/>
Astra 2000P
<br/>
Genius ColorPage-Life Pro
</p>
<p>This backend handles 75x75, 150x150, 300x300, 600x600 and 600x1200 for 1220P/1600P/2000P dpi scan resolutions, and 75x75, 150x150, 300x300 and 300x600 for 610P. In color and gray levels, there is a software lineart mode.</p>
<p>The new generation models share a newer version of the 610P ASIC embedded in an EPAT chip. Only parts such as CCD and ADC change from one to another. They even all reports being UMAX Astra 1220P via IEEE1284. There isn't a software method to recognize them properly. Under windows, model is set by the driver installed, regardless of the hardware.</p>
<dl> 
<dt><b>EPP/ECP MODES ONLY</b></dt> 
<dd>The current version of the backend uses only EPP or ECP mode to communicate with the scanner. PS/2 mode isn't implemented. The 610P only use SPP. It is recommended that you set your parallel port to EPP in BIOS with the current version of this backend. You can leave it to ECP or ECP+EPP, but in this case you may not use ppdev but only direct hardware access if you have to use ECP. ECPEPP will only work if you use a 2.4 or 2.6 kernel with ppdev character device support.</dd>
</dl>
<p>This backend does support parport sharing only <i>if you have a kernel with ppdev support.</i></p>
<p>Note that if you don't use the ppdev character device, the backend needs to run as root. To allow user access to the scanner run the backend through the network interface (see <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) and <b><a href="/docs/linux/man/5-sane-net/">sane-net</a></b>(5)). A more relaxed solution (security wise) is to add suid bit to the frontend (see <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1)). The backend drops root privileges as soon as it can, right after gaining direct access to I/O ports, which lessen risks of being root.</p>
 <h2>DEVICE NAMES</h2>
<p>This backend expects device names of the form:</p>

<p><i>port value</i></p>
<p>Where <b>value</b> is:</p>
 <dl> 
<dt>auto</dt> 
<dd>autodetect all parallel ports and probe them for scanner</dd> 
<dt>safe-auto</dt> 
<dd>autodetect all parallel ports and probe them for scanner, but does not try direct hardware access</dd> 
<dt><i>/dev/ppi0</i></dt> 
<dd>uses *BSD ppi device, depending on the number of available parallel port, you have to use <i>/dev/ppi1</i>, <i>/dev/ppi2</i>, ...</dd> 
<dt><i>/dev/parport0</i></dt> 
<dd>uses Linux ppdev device, depending on the number of available parallel port, you have to use <i>/dev/parport1</i>, <i>/dev/parport2</i>, ...</dd> 
<dt>0x378</dt> 
<dd>does direct hardware access on the given address. Usual values are 0x378, 0x278, 0x3BC. In this case, you have to run the backend as root (*BSD and Linux), or with 'IOPL=yes' on OS/2</dd>
</dl> <p><b>NOTE:</b> in all cases, you must have sufficient privileges to get access to the chosen device or address. Depending on the security settings, devices may not be available for all users. You have to change permissions on the <i>/dev/ppi*</i> or <i>/dev/parport*</i> devices. <br/> You can rename any device using the</p>

<p><i>name devname</i>
<br/>
<i>model model</i>
<br/>
<i>vendor vendor</i></p>
<p>options. These options apply to the last port option.</p>
 <h2>CONFIGURATION</h2>
<p>Please make sure to edit <i>umax_pp.conf</i> <b>before</b> you use the backend.</p>
<p>The contents of the <i>umax_pp.conf</i> file is a list of options and device names that correspond to Umax scanners. Empty lines and lines starting with a hash mark (#) are ignored.</p>
<p>The eight options supported are <b>red-gain</b>, <b>green-gain</b>, <b>blue-gain</b>, <b>red-offset</b>, <b>green-offset</b>, <b>blue-offset</b>, <b>astra</b>, and <b>buffer</b>.</p>
<p>Options <b>red-gain</b>, <b>green-gain</b> and <b>blue-gain</b> allow you to adjust the sensitivity of your scanner for the given color. Values range from 0 (lowest gain) to 15 (highest). If the advanced option &quot;Gain&quot; isn't checked in the frontend, the backend does automatic gain calibration, and do not use user provided values.</p>

<p>Options <b>red-offset</b>, <b>green-offset</b> and <b>blue-offset</b> allow you to adjust the offset of your scanner for the given color. Values range from 0 (lowest offset) to 15 (highest).</p>
<p>Option <b>astra</b> allows you to change the model of your scanner. Current auto detection is based on side effects on scanning when using 1220P command set on other models, so it may fail on unknown hardware combination. Valid values are 610, 1220, 1600 and 2000. It is useful only when autodetection fails to detect properly your scanner model. If your scanner work properly but is reported wrongly, let it be that way. The only valid case to change the model is when your scanner produces &quot;black&quot; or &quot;inverted&quot; scans. In this case you can put the model. Be aware that it will prevent scanner model autodetection.</p>
<p>Option <b>buffer</b> allows you to change the size of the scan buffer. The size must be specified in bytes. The default value is 2 megabytes. Decreasing this value will improve the smoothness of progress bar in the frontend, but will stall the scan more often.</p>

 <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/umax_pp.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-umax_pp.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-umax_pp.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_UMAX_PP</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.  </dd>
</dl>
 <pre>level   debug output
------- ------------------------------
 0       nothing
 1       errors
 2       warnings &amp; minor errors
 3       additional information
 4       debug information
 5       code flow (not supported yet)
 6       special debug information</pre> <dl> 
<dt><b>SANE_DEBUG_UMAX_PP_LOW</b></dt> 
<dd>This variable sets the debug level for the SANE interface for the Umax ASIC. Note that enabling this will spam your terminal with some million lines of debug output.  </dd>
</dl>
 <pre>level   debug output
------- -------------------------------
 0       nothing
 1       errors
 8       command blocks
 16      detailed code flow
 32      dump datafiles
 255     everything</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-net/">sane-net</a></b>(5), <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8)</p>

<dl> 
<dt>For latest bug fixes and information see</dt> 
<dd><i>http://umax1220p.sourceforge.net/</i>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Stéphane Voltz &lt;<i>stef.dev@free.fr</i>&gt;</p>
 <h2>CREDITS</h2>
<p>Support for the 610P has been made possible thank to an hardware donation by William Stuart.</p>
 <h2>BUG REPORTS</h2>
<p>If something doesn't work, please contact me. But I need some information about your scanner to be able to help you...</p>

<dl> 
<dt><i>SANE version</i></dt> 
<dd>Run <i>scanimage -V</i> to determine this</dd> 
<dt><i>the backend version and your scanner hardware</i></dt> 
<dd>Run <i>SANE_DEBUG_UMAX_PP=255 scanimage -L 2&gt;log</i> as root. If you don't get any output from the <b>sane-umax_pp</b> backend, make sure a line &quot;umax_pp&quot; is included into your <i>/etc/sane.d/dll.conf</i> file. If your scanner isn't detected, make sure you've defined the right port address, or the correct device in your <i>umax_pp.conf</i> file.</dd> 
<dt><i>the name of your scanner/vendor</i></dt> 
<dd>also a worthy information. Please also include the optical resolution and lamp type of your scanner, both can be found in the manual of your scanner.</dd> 
<dt><i>any further comments</i></dt> 
<dd>if you have comments about the documentation (what could be done better), or you think I should know something, please include it.</dd>
</dl>
