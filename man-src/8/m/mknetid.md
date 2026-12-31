---
title: "mknetid(8)"
name: "mknetid"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mknetid/"
description: "mknetid – generate data for netid map"
---

<p>mknetid – generate data for netid map</p> <h2>SYNOPSIS</h2>
<p>/usr/lib/yp/mknetid [-q] [-h hosts] [-p passwd] [-g group] [-d domain] [-n netid]</p><p>/usr/lib/yp/mknetid --version</p><h2>DESCRIPTION</h2>
<p><b>mknetid</b> generates the <i>netid.byname</i> NIS map from the contents of the <a href="/docs/linux/man/5-group/">group</a>(5), <a href="/docs/linux/man/5-passwd/">passwd</a>(5), <a href="/docs/linux/man/5-hosts/">hosts</a>(5) and netid files. It checks for multiple entrys of netids and warn for them or filters them out. It is only called by /var/yp/Makefile when rebuilding the NIS map.</p> <h2>OPTIONS</h2>
<p><b>-q</b></p>
<p>This flag turns on 'quiet' mode, don't print a warning message when finding an duplicate netid entry.</p>
<p><b>-h</b><i> hosts</i></p>
<p>The <b>-h</b> flag can be used to specify the use of another hosts file than the default /etc/hosts.</p>
<p><b>-p</b><i> passwd</i></p>
<p>The <b>-p</b> flag can be used to specify the use of another passwd file than the default /etc/passwd.</p>
<p><b>-g</b><i> group</i></p>
<p>The <b>-g</b> flag can be used to specify the use of another group file than the default /etc/group.</p>
<p><b>-n</b><i> netid</i></p>
<p>The <b>-n</b> flag can be used to specify the use of another netid file than the default /etc/netid.</p>
<p><b>-d</b><i> domain</i></p>
<p>The <b>mknetid</b> command uses the system domainname by default. If it is not set or you whish to override it, you must use the <b>-d</b> parameter.</p>
<p><b>--version</b></p>
<p>Prints the version number</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>groups file</p>
<p>/etc/hosts</p>
<p>hosts database</p>
<p>/etc/netid</p>
<p>netname database</p>
<p>/etc/passwd</p>
<p>password file</p> <h2>SEE ALSO</h2>
<p><b>passwd</b>(8), <b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/5-hosts/">hosts</a></b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p> <h2>AUTHOR</h2>
<p><b>mknetid</b> was written by Thorsten Kukuk &lt;kukuk@linux-nis.org&gt;.</p>
