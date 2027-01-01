---
title: "slrn_getdescs(8)"
name: "slrn_getdescs"
section: "8"
letter: "s"
url: "/docs/linux/man/8-slrn_getdescs/"
description: "slrn_getdescs – weekly update of newsgroups descriptions file"
---

<p>slrn_getdescs – weekly update of newsgroups descriptions file</p> <h2>SYNOPSIS</h2>
<pre><code>slrn_getdescs [interval]</code></pre><h2>DESCRIPTION</h2>
<p><b>slrn_getdescs</b> is a script that should be run periodically to update slrn's newsgroup descriptions file, /var/lib/slrn/newsgroups.dsc . <b>slrn_getdescs</b> may be run as often as is desired, but it will only update the file once per week (or how ever many days are specified with the interval parameter, if it is used).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Joey Hess, for the Debian GNU/Linux system.</p>
