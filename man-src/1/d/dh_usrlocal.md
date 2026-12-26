---

title: "dh_usrlocal(1)"
name: "dh_usrlocal"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_usrlocal/"
description: "dh_usrlocal – migrate usr/local directories to maintainer scripts"
---

<p>dh_usrlocal – migrate usr/local directories to maintainer scripts</p> <h2>SYNOPSIS</h2>
<pre><code>dh_usrlocal [debhelper options] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_usrlocal</b> is a debhelper program that can be used for building packages that will provide a subdirectory in <i>/usr/local</i> when installed.</p>
<p>It finds subdirectories of <i>usr/local</i> in the package build directory, and removes them, replacing them with maintainer script snippets (unless <b>-n</b> is used) to create the directories at install time, and remove them when the package is removed, in a manner compliant with Debian policy. These snippets are inserted into the maintainer scripts by <b>dh_installdeb</b>. See <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1) for an explanation of debhelper maintainer script snippets.</p>
<p>When the <i>DEB_RULES_REQUIRES_ROOT</i> environment variable is not (effectively) <i>binary-targets</i>, the directories in <i>/usr/local</i> will be handled as if they were owned by root:root (see below).</p>
<p>When the <i>DEB_RULES_REQUIRES_ROOT</i> environment variable has an effective value of <i>binary-targets</i>, the owners, groups and permissions will be preserved with the sole exception where the directory is owned by root:root.</p>
<p>If a directory is owned by root:root, then ownership will be determined at install time. The ownership and permission bits will either be root:root mode 0755 or root:staff mode 02775. The actual choice depends on whether the system has <i>/etc/staff-group-for-usr-local</i> (as documented in the Debian Policy Manual §9.1.2 since version 4.1.4)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>prerm</i> scripts.</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>CONFORMS TO</h2>
<p>Debian policy, version 2.2</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Andrew Stribblehill &lt;ads@debian.org&gt;</p>
