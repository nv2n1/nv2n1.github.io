---
title: "which-pkg-broke(1)"
name: "which-pkg-broke"
section: "1"
letter: "w"
url: "/docs/linux/man/1-which-pkg-broke/"
description: "which-pkg-broke – find which package might have broken another"
---

<p>which-pkg-broke – find which package might have broken another</p> <h2>SYNOPSIS</h2>
<pre><code>which-pkg-broke package</code></pre><h2>DESCRIPTION</h2>
<p>The <b>which-pkg-broke</b> program will retrieve a list of the named package and all its dependencies sorted by the time they were installed on the system (as determined from the mtime information of <b>/var/lib/dpkg/info/*.list</b> .</p>
<p>This tool makes it possible for a system admin to obtain information that might correlate installation of package dependencies with a package breakage in order to find which package update might be responsible for the breakage.</p>
 <h2>EXAMPLES</h2>
<p>This tool can be useful determine which package dependencies were upgraded more recently and might be associated with the bug that is being observed. For example, if aptitude stops working properly, an administrator can run:</p>
<p><b>$ which-pkg-broke aptitude</b> <br/> Package &lt;libapt-pkg-libc6.3-5-3.3&gt; has no install time info <br/> libdb1-compat Fri Aug 8 03:02:11 2003 <br/> libsigc++-1.2-5c102 Fri Aug 8 05:15:58 2003 <br/> aptitude Sun Jan 11 17:38:06 2004 <br/> libncurses5 Sun Jan 18 08:11:05 2004 <br/> libc6 Thu Jan 22 07:55:10 2004 <br/> libgcc1 Tue Jan 27 07:37:22 2004 <br/> gcc-3.3-base Tue Jan 27 07:37:31 2004 <br/> libstdc++5 Tue Jan 27 07:37:32 2004</p>
<p>So depending on exactly when the misbehaviour started, there may be a reason to point the finger at a more-recently updated library like <b>libstdc++</b> or <b>libncurses</b>, which are more-recently installed than aptitude itself.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rc-alert/">rc-alert</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p><b>which-pkg-broke</b> was written by Bill Gribble &lt;grib AT billgribble.com&gt;</p>
<p>This manual page was written by Javier Fernandez-Sanguino for the Debian GNU/Linux distribution.</p>
