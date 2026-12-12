---

title: "backintime-gnome(1)"
name: "backintime-gnome"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backintime-gnome/"
description: "backintime-gnome – a simple backup tool for Gnome."
---

<p> backintime-gnome &#8211; a simple backup tool for Gnome.</p>
<h2>SYNOPSIS</h2>
<p> <code>backintime-gnome</code> [ [--snapshots] path | --backup | --backup-job | --snapshots-path | --snapshots-list | --snapshots-list-path | --last-snapshot | --last-snapshot-path | --help | --version | --license ]</p>
<h2>DESCRIPTION</h2>
<p> Back In Time is a simple backup tool for Linux. This is the Gnome version. For more information about Back In Time see backintime man page. </p>
<p> If you want to run it as root you need to use &#8216;gksu&#8217;.</p>
<h2>OPTIONS</h2>
<dl>
<dt>path</dt>
<dd> go directly to the specified file/folder</dd>
<dt>-s, --snapshots</dt>
<dd> show snapshots dialog for the specified path (only if there is no other dialog displayed)</dd>
<dt>-b, --backup</dt>
<dd> take a snapshot now (if needed)</dd>
<dt>--backup-job</dt>
<dd> take a snapshot (if needed) depending on schedule rules (used for cron jobs)</dd>
<dt>--snapshots-path</dt>
<dd> display path where is saves the snapshots (if configured)</dd>
<dt>--snapshots-list</dt>
<dd> display the list of snapshot IDs (if any)</dd>
<dt>--snapshots-list-path</dt>
<dd> display the paths to snapshots (if any)</dd>
<dt>--last-snapshot</dt>
<dd> display last snapshot ID (if any)</dd>
<dt>--last-snapshot-path</dt>
<dd> display the path to the last snapshot (if any)</dd>
<dt>-h, --help</dt>
<dd> display a short help</dd>
<dt>-v, --version</dt>
<dd> show version</dd>
<dt>--license</dt>
<dd> show license</dd></dl>
<h2>SEE ALSO</h2>
<p> backintime, backintime-kde4. </p>
<p> Back In Time also has a website: <a rel="nofollow" href="http://backintime.le-web.org">http://backintime.le-web.org</a></p>
<h2>AUTHOR</h2>
<p> This manual page was written by Oprea Dan (&lt;dan [at] le-web.org&gt;). </p>
