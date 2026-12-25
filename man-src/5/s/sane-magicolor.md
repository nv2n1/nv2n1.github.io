---
title: "sane-magicolor(5)"
name: "sane-magicolor"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-magicolor/"
description: "sane-magicolor – SANE backend for KONICA MINOLTA magicolor and Toshiba TEC e-STUDIO scanners"
---

<p>sane-magicolor – SANE backend for KONICA MINOLTA magicolor and Toshiba TEC e-STUDIO scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-magicolor</b> backend supports KONICA MINOLTA magicolor and Toshiba TEC e-STUDIO scanners connected via USB or LAN.</p> <h2>SUPPORTED DEVICES</h2>
<p>The following scanner should work with this backend:</p>
<p>Device Details <br/> ----------------------------- <br/> Vendor: KONICA MINOLTA <br/> Model: magicolor 1690MF <br/> Vendor: Toshiba TEC <br/> Model: e-STUDIO2323AM</p>
 <h2>CONFIGURATION</h2>
<p>This section describes the backend's configuration file entries. The file is located at:</p>
<dl> 
 
<dd><i>/etc/sane.d/magicolor.conf</i></dd>
</dl>
<p>For a proper setup, at least one of the following entries are needed:</p>
<dl> 
 
<dd><i>net autodiscovery</i> <br/> <i>net [IP ADDRESS] [DEVICE-ID]</i> <br/> <i>usb</i> <br/> <i>usb [VENDOR-ID] [DEVICE-ID]</i>  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/magicolor.conf</i></dt> 
<dd>The backend configuration file</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-magicolor.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-magicolor.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>/tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_MAGICOLOR</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: export SANE_DEBUG_MAGICOLOR=127</p> <p>To obtain debug messages from the backend, set this environment variable before calling your favorite frontend (e.g. <b>xscanimage</b>(1)).</p> <p>Example: SANE_DEBUG_MAGICOLOR=65 xscanimage</p> </dd>
</dl> <h2>KNOWN BUGS AND RESTRICTIONS</h2>
<p>Large color scans may sometimes timeout due to unknown reasons (the scanner simply stops returning data).</p>
<p>Cancelling large scans may lock up the scanner.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <br/> <i>http://wiki.kainhofer.com/hardware/magicolor_scan</i></p>
 <h2>AUTHOR</h2>
<p>Reinhold Kainhofer &lt;<i>reinhold@kainhofer.com</i>&gt;</p>
