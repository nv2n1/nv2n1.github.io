---
title: "sane-ricoh2(5)"
name: "sane-ricoh2"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-ricoh2/"
description: "sane-ricoh2 – SANE backend for Ricoh flatbed scanners"
---

<p>sane-ricoh2 – SANE backend for Ricoh flatbed scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-ricoh2</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the following Ricoh flatbed scanners:</p>

<p>SG-3110SFNw
<br/>
SG-3100SNw
<br/>
SP-100SU
<br/>
SP-111SU (SP-112SU)</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-ricoh2.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-ricoh2.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>OPTIONS</h2>
<p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in programs like <b>xscanimage</b>(1) or <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1).</p>
<p>The following options are supported by ricoh2:</p>
<p><b>--mode color|gray</b></p>

<p>Color or grayscale mode.</p>
<p><b>--resolution 300|600</b></p>

<p>DPI resolution.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_RICOH2</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Stanislav Yuzvinsky</p>
