---
title: "sane-nec(5)"
name: "sane-nec"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-nec/"
description: "sane-nec – SANE backend for NEC scanners"
---

<p>sane-nec – SANE backend for NEC scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-nec</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to NEC SCSI scanners. This backend should be considered <b>alpha-quality</b> software! In the current state it is known to work with PC-IN500/4C scanners. Other MultiReader scanner series are not supported. PC-IN 500/4C and MultiReader scanner are only sold in Japan (except Multi Reader PetiScan).</p>
<p>For other scanners, it may or may not work.</p>
<p>The backend has the following known problems:</p> <dl> 
<dt>- ColorLineart mode is not supported.</dt> 
 
<dt>- Device name is fixed to <i>/dev/scanner</i></dt> 

</dl> <p>At present, the following scanners are known to work with this backend.</p>
 <pre>Vendor Product id
------ -----------
NEC    PC-IN500/4C</pre>  <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/nec.conf</i></dt> 
<dd>The backend configuration file.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-nec.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-nec.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_NEC</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5)</p>
 <h2>AUTHORS</h2>
<p>Kazuya Fukuda</p>
