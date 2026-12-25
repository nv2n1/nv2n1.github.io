---
title: "sane-pnm(5)"
name: "sane-pnm"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-pnm/"
description: "sane-pnm – SANE PNM image reader pseudo-backend"
---

<p>sane-pnm – SANE PNM image reader pseudo-backend</p>
 <h2>DESCRIPTION</h2>
<p>The <b>sane-pnm</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to PNM (Portable aNyMap files, which covers PBM bitmap files, PGM grayscale files, and PPM pixmap files). The purpose of this backend is primarily to aid in debugging of SANE frontends. It also serves as an illustrative example of a minimal SANE backend.</p> <h2>DEVICE NAMES</h2>
<p>This backend provides two devices called <b>0</b> and <b>1.</b></p>
 <h2>CONFIGURATION</h2>
<p>No configuration required.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-pnm.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-pnm.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_PNM</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.  </dd>
</dl> <h2>BUGS</h2>
<p>If the <b>sane-pnm</b> backend is installed and <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) is used to allow users on remote computers to scan on the local machine, PNM files can be read by the remote user. This is limited to the files <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) can access (usually it's running as user &quot;sane&quot;). All PNM files can be read if <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) runs as root which isn't recommended anyway. The <b>sane-pnm</b> backend is disabled by default. If you want to use it, enable it with configure (see <i>configure --help</i> for details). Be sure that only trusted users can access the <b>sane-pnm</b> backend over <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>Andreas Beck, Gordon Matzigkeit, and David Mosberger</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8)</p>
