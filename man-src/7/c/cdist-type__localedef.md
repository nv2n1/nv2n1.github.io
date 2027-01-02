---
title: "cdist-type__localedef(7)"
name: "cdist-type__localedef"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__localedef/"
description: "cdist-type__localedef – Define and remove system locales"
---

<p>cdist-type__localedef – Define and remove system locales</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to define locales on the system using <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1) or remove them. On systems that don't support definition of new locales, the type will raise an error.</p>
<p><b>NB:</b> This type respects the glibc <b>locale.alias</b> file, i.e. it defines alias locales or deletes aliases of a locale when it is removed. It is not possible, however, to use alias names to define locales or only remove certain aliases of a locale.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd><b>present</b> or <b>absent</b>. Defaults to <b>present</b>.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Add locale de_CH.UTF-8
__localedef de_CH.UTF-8
# Same as above, but more explicit
__localedef de_CH.UTF-8 --state present
# Remove colourful British English
__localedef en_GB.UTF-8 --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1), <b>cdist-type__locale_system</b>(7)</p> <h2>AUTHORS</h2>
<pre>Dennis Camera &lt;&lt;dennis.camera--@--ssrq-sds-fds.ch&gt;&gt;
Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2013-2019 Nico Schottelius, 2020 Dennis Camera. Free use of this software is granted under the terms of the GNU General Public License version 3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
