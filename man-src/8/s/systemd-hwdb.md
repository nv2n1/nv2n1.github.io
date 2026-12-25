---
title: "systemd-hwdb(8)"
name: "systemd-hwdb"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-hwdb/"
description: "systemd-hwdb – hardware database management tool"
---

<p>systemd-hwdb – hardware database management tool</p> <h2>SYNOPSIS</h2>
<p>systemd-hwdb [options] update</p><p>systemd-hwdb [options] query modalias</p><h2>DESCRIPTION</h2>
<p><b>systemd-hwdb</b> expects a command and command specific arguments. It manages the binary hardware database.</p> <h2>OPTIONS</h2>
<p><b>--usr</b></p>
<p>Generate in /usr/lib/udev instead of /etc/udev.</p><p>Added in version 219.</p> <p><b>-r</b>, <b>--root=</b><b></b><i>PATH</i></p>
<p>Alternate root path in the filesystem.</p><p>Added in version 219.</p> <p><b>-s</b>, <b>--strict</b></p>
<p>When updating, return non-zero exit value on any parsing error.</p><p>Added in version 239.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p> <h3>systemd-hwdb [<i>options</i>] update</h3>
<p>Update the binary database.</p> <h3>systemd-hwdb [<i>options</i>] query <i>MODALIAS</i></h3>
<p>Query database and print result.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) <b><a href="/docs/linux/man/7-hwdb/">hwdb</a></b>(7)</p>
