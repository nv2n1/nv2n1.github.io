---

title: "systemd-cgls(1)"
name: "systemd-cgls"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-cgls/"
description: "systemd-cgls – Recursively show control group contents"
---

<p>systemd-cgls – Recursively show control group contents</p> <h2>SYNOPSIS</h2>
<p>systemd-cgls [OPTIONS...] [CGROUP...]</p><p>systemd-cgls [OPTIONS...] --unit|--user-unit [UNIT...]</p><h2>DESCRIPTION</h2>
<p><b>systemd-cgls</b> recursively shows the contents of the selected Linux control group hierarchy in a tree. If arguments are specified, shows all member processes of the specified control groups plus all their subgroups and their members. The control groups may either be specified by their full file paths or are assumed in the systemd control group hierarchy. If no argument is specified and the current working directory is beneath the control group mount point /sys/fs/cgroup/, shows the contents of the control group the working directory refers to. Otherwise, the full systemd control group hierarchy is shown.</p>
<p>By default, empty control groups are not shown.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--all</b></p>
<p>Do not hide empty control groups in the output.</p>
<p><b>-l</b>, <b>--full</b></p>
<p>Do not ellipsize process tree members.</p><p>Added in version 198.</p> <p><b>-u</b>, <b>--unit</b></p>
<p>Show cgroup subtrees for the specified units.</p><p>Added in version 233.</p> <p><b>--user-unit</b></p>
<p>Show cgroup subtrees for the specified user units.</p><p>Added in version 233.</p> <p><b>-k</b></p>
<p>Include kernel threads in output.</p>
<p><b>-M </b><b></b><i>MACHINE</i>, <b>--machine=</b><b></b><i>MACHINE</i></p>
<p>Limit control groups shown to the part corresponding to the container <i>MACHINE</i>.</p><p>Added in version 203.</p> <p><b>--xattr[=BOOL]</b>, <b>-x</b></p>
<p>Controls whether to include information about extended attributes of the listed control groups in the output. With the long option only, optionally accepts a boolean value. Defaults to no.</p><p>Added in version 250.</p> <p><b>--cgroup-id[=BOOL]</b>, <b>-c</b></p>
<p>Controls whether to include the numeric ID of the listed control groups in the output. With the long option only, optionally accepts a boolean value. Defaults to no.</p><p>Added in version 250.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-systemd-cgtop/">systemd-cgtop</a></b>(1), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1)</p>
