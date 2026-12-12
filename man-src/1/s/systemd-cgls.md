---

title: "systemd-cgls(1)"
name: "systemd-cgls"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-cgls/"
description: "systemd-cgls – Recursively show control group contents"
---

<p> systemd-cgls &#8211; Recursively show control group contents </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>systemd-cgls</code> [OPTIONS&#8230;] [CGROUP&#8230;]</dt>
<dt> <code>systemd-cgls</code> [OPTIONS&#8230;] <code>--unit</code>|<code>--user-unit</code> [UNIT&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>systemd-cgls</code></p>
<dd>recursively shows the contents of the selected Linux control group hierarchy in a tree. If arguments are specified, shows all member processes of the specified control groups plus all their subgroups and their members. The control groups may either be specified by their full file paths or are assumed in the systemd control group hierarchy. If no argument is specified and the current working directory is beneath the control group mount point /sys/fs/cgroup/, shows the contents of the control group the working directory refers to. Otherwise, the full systemd control group hierarchy is shown. </dd>
<p> By default, empty control groups are not shown.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>--all</code></p>
<dl>
<dd> Do not hide empty control groups in the output.</dd></dl>
<p> <code>-l</code>, <code>--full</code></p>
<dl>
<dd> Do not ellipsize process tree members.</dd></dl>
<p> <code>-u</code>, <code>--unit</code></p>
<dl>
<dd> Show cgroup subtrees for the specified units.</dd></dl>
<p> <code>--user-unit</code></p>
<dl>
<dd> Show cgroup subtrees for the specified user units.</dd></dl>
<p> <code>-k</code></p>
<dl>
<dd> Include kernel threads in output.</dd></dl>
<p> <code>-M </code><i>MACHINE</i>, <code>--machine=</code><i>MACHINE</i></p>
<dl>
<dd> Limit control groups shown to the part corresponding to the container <i>MACHINE</i>.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Print a short help text and exit.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Print a short version string and exit.</dd></dl>
<p> <code>--no-pager</code></p>
<dl>
<dd> Do not pipe output into a pager.</dd></dl>
<h2>EXIT STATUS</h2>
<p> On success, 0 is returned, a non-zero failure code otherwise.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-systemd/">systemd</a></code>(1), <code><a href="/docs/linux/man/1-systemctl/">systemctl</a></code>(1), <code><a href="/docs/linux/man/1-systemd-cgtop/">systemd-cgtop</a></code>(1), <code><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></code>(1), <code><a href="/docs/linux/man/1-ps/">ps</a></code>(1) </p>
