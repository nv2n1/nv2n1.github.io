---
title: "sane-coolscan(5)"
name: "sane-coolscan"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-coolscan/"
description: "sane-coolscan – SANE backend for Nikon film-scanners"
---

<p>sane-coolscan – SANE backend for Nikon film-scanners</p>
 <h2>ABOUT THIS FILE</h2>
<p>This file is a short description of the coolscan backend for <b>SANE</b>.</p>
 <h2>DESCRIPTION</h2>
<p>The <b>sane-coolscan</b> library implements a SANE backend that provides the interface to the following Nikon Coolscan Film scanners: Nikon LS20, LS30, LS1000, LS2000.</p>
<p><b>Even though the backend has worked for a number of people, there are still some</b> problems, especially in combination with some SCSI card/drivers (AHA-1505/aha152x.o) and the autofocus command. You should consider this backend 'alpha' and be careful when using it the first time.</p>
 <h2>CONFIGURATION</h2>
<p>The configuration file for this backend resides in <i>/etc/sane.d/coolscan.conf</i>.</p>
<p>Its content is a list of device names that correspond to Nikon Coolscan scanners. Empty lines and lines starting with a hash mark (#) are ignored. A sample configuration file is shown below:</p>

<pre> #scsi Vendor Model Type
 scsi Nikon * Scanner
 /dev/scanner</pre>
<p>The special device name must be a generic SCSI device or a symlink to such a device. To find out to which device your scanner is assigned and how you can set the permissions of that device, have a look at <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5).</p>
 <h2>SCSI ADAPTER TIPS</h2>
<p>Some SCSI-adapters and low-level SCSI drivers do not work correctly with this backend and the Coolscan scanners. These systems hang when the autofocus command is send to the Scanner. To see a list of which card/driver combinations work or don't work have a look at: <i>http://andreas.rick.free.fr/sane/autofocus.html.</i></p>
 <h2>FILES</h2>
<dl> 
<dt>The backend configuration file:</dt> 
<dd><i>/etc/sane.d/coolscan.conf</i></dd> 
<dt>The static library implementing this backend:</dt> 
<dd><i>/usr/lib/x86_64-linux-gnu/sane/libsane-coolscan.a</i></dd> 
<dt>The shared library implementing this backend:</dt> 
<dd><i>/usr/lib/x86_64-linux-gnu/sane/libsane-coolscan.so</i> (present on systems that support dynamic loading)  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_COOLSCAN</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity. <p>Examples:</p> <p>On bash: <br/> export SANE_DEBUG_COOLSCAN=8</p> <p>On csh: <br/> setenv SANE_DEBUG_COOLSCAN 8</p>  </dd>
</dl> <h2>BUGS</h2>
<p>The autofocus command does not work with some SCSI card/driver combinations.</p>
<p>The gamma table is not implemented for the LS1000 yet.</p>
<p>The dust-removal is not working yet.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5)</p>

<dl> 
<dt><i>http://andreas.rick.free.fr/sane/</i></dt> 
<dd>The homepage of this backend.</dd> 
<dt><i>http://www.sema.be/coolscan/</i></dt> 
<dd>The original version of the coolscan backend by Didier.  </dd>
</dl> <h2>THANKS TO</h2>
<p>Didier Carlier - For writing the original Coolscan backend (without it I would not have started this).</p>
<p>Oliver Rauch - For adapting xsane so quickly to the infrared stuff.</p>
<p>All the other people working on SANE.</p>
 <h2>AUTHOR</h2>
<p>Andreas Rick</p>
 <h2>EMAIL-CONTACT</h2>
<p><i>andreas.rick@free.fr</i></p>
