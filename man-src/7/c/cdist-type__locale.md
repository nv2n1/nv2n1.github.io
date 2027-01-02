---
title: "cdist-type__locale(7)"
name: "cdist-type__locale"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__locale/"
description: "cdist-type__locale – Configure locales"
---

<p>cdist-type__locale – Configure locales</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to setup locales. On systems that don't support locale setting like alpine/musl libc, it is a no-op.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to present</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Add locale de_CH.UTF-8
__locale de_CH.UTF-8
# Same as above, but more explicit
__locale de_CH.UTF-8 --state present
# Remove colourful British English
__locale en_GB.UTF-8 --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1), <b>cdist-type__locale_system</b>(7)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013-2019 Nico Schottelius. Free use of this software is granted under the terms of the GNU General Public License version 3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
