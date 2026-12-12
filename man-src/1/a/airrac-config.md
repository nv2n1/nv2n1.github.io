---

title: "airrac-config(1)"
name: "airrac-config"
section: "1"
letter: "a"
url: "/docs/linux/man/1-airrac-config/"
description: "airrac-config –"
---

<p> airrac-config &#8211; </p>
<pre>
    Configuration Script for the C++ Simulated Revenue Accounting (RAC) System Library
</pre>
<h2>SYNOPSIS</h2>
<p> <code>airrac-config</code> [&#8211;prefix] [&#8211;version] [&#8211;libs] [&#8211;cflags]</p>
<h2>DESCRIPTION</h2>
<p> <i>airrac-config</i> is a tool that is used by configure to determine the compiler and linker flags that should be used to compile and link programs that use <i>AirRAC</i>. It is also used internally by the .m4 macros, that are included with <i>AirRAC</i>, for GNU autoconf.</p>
<h2>OPTIONS</h2>
<p> <i>airrac-config</i> accepts the following options: </p>
<p> <code>--help</code> </p>
<p>&nbsp;Display this help and exit </p>
<p> <code>--prefix</code> </p>
<p>&nbsp;Show the AirRAC installation prefix. </p>
<p> <code>--version</code> </p>
<p>&nbsp;Print the currently installed version of AirRAC on the standard output. </p>
<p> <code>--libs</code> </p>
<p>&nbsp;Print the linker flags that are necessary to link with the AirRAC library. </p>
<p> <code>--cflags</code> </p>
<p>&nbsp;Print the compiler flags that are necessary to compile with the AirRAC library. </p>
<p> <code>--sampledir</code> </p>
<p>&nbsp;Show where the&nbsp;(StdAir CSV)&nbsp;sample files are located. </p>
<p> <code>--mandir</code> </p>
<p>&nbsp;Show where the manual pages are located. </p>
<p> <code>--infodir</code> </p>
<p>&nbsp;Show where the information pages are located. </p>
<p> <code>--docdir</code> </p>
<p>&nbsp;Show the documentation base directory. </p>
<p> <code>--htmldocpath</code> </p>
<p>&nbsp;Show where the HTML documentation is located. </p>
<p> <code>--refmanpath</code> </p>
<p>&nbsp;Show where the PDF documentation is located.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-airrac/">airrac</a>(1)</code>, <code>boost-config</code>(1), <code><a href="/docs/linux/man/3-airrac-library/">airrac-library</a></code>(3)</p>
<h2>COPYRIGHT</h2>
<p> Copyright © 2009-2011 Denis Arnaud </p>
<p> See the COPYING file for more information on the (LGPLv2+) license, or directly on Internet: </p>
<p>&nbsp;<a rel="nofollow" href="http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html">http://www.gnu.org/licenses/old-licenses/lgpl-2.1.html</a>&nbsp; </p>
