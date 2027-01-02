---
title: "st_snapshot.hourly(1)"
name: "st_snapshot-hourly"
section: "1"
letter: "s"
url: "/docs/linux/man/1-st_snapshot-hourly/"
description: "st_snapshot.hourly – wrapper for st_snapshot"
---

<p>st_snapshot.hourly – wrapper for st_snapshot</p> <h2>SYNOPSIS</h2>
<pre><code>st_snapshot.hourly</code></pre><h2>DESCRIPTION</h2>
<p><b>st_snapshot.hourly</b> is a wrapper for <b>st_snapshot</b>. <b>st_snapshot.hourly</b> is to be run from cron.</p>
<p>It checks existence of the files /etc/systraq/i_want_a_broken_systraq and /etc/systraq/systraq_is_unconfigured . The file i_want_a_broken_systraq typically is empty; if it exists, <b>st_snapshot.hourly</b> exits immediately. Existence of this file &quot;breaks&quot; systraq: systraq will no longer warn when system configuration files changes, but will remain silent. If systraq_is_unconfigured exists, its contents are displayed and <b>st_snapshot.hourly</b> exits. The file systraq_is_unconfigured typically holds instructions on how to configure systraq, an example systraq_is_unconfigured file is shipped with the systraq tarball. If both files are missing, <b>st_snapshot</b> is called with appropriate arguments, either in &quot;root&quot; or in &quot;public&quot;-mode, depending on the ST_MODE environment variable.</p>
<p>Since the systraq tarball behaves sanely on a fresh default install, systraq_is_unconfigured is <i>not</i> installed by default. However, people preparing systraq binary packages typically can make good use of this file.</p>
<p>When systraq is installed from tarball the systraq cronjobs are not enabled. One typically enables them <i>after</i> having configured systraq, especially after the <b>st_snapshot</b> listfiles snapshot_pub.list, snapshot_pub.homelist, snapshot_root.list and snapshot_root.homelist in /etc/systraq are created. However, binary systraq packages typically enable the cronjobs without enforcing one-fits-all listfiles on the user.</p> <h2>ENVIRONMENT</h2>
<p>ST_MODE</p>
<p>If set to &quot;root&quot;, run st_snapshot in root-mode.</p>
<p>ST_SUM</p>
<p>Command for calculating file checksums. E.g. sha256sum, sha512sum, sha384sum, sha224sum or sha1sum. If unset, sha256sum is used. If unset and sha256sum is not found on the system while md5sum is found, md5sum is used and a warning is printed. Else, the script prints an error message and exits. ST_SUM is passed to and used by st_snapshot.</p> <h2>FILES</h2>
<p>/etc/systraq/i_want_a_broken_systraq, /etc/systraq/systraq_is_unconfigured.</p> <h2>SEE ALSO</h2>
<p>st_snapshot (1), The systraq Manual.</p> <h2>VERSION</h2>
<p>20260328</p> <h2>AUTHOR</h2>
<p><b>Joost van Baal-Ilić</b> &lt;joostvb-systraq-20151105@mdcc.cx&gt;</p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joost van Baal-Ilić <br/>
</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>
