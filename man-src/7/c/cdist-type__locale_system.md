---
title: "cdist-type__locale_system(7)"
name: "cdist-type__locale_system"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__locale_system/"
description: "cdist-type__locale_system – Set system-wide locale"
---

<p>cdist-type__locale_system – Set system-wide locale</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to modify system-wide locale. The name of the locale category is given as the object id (usually you are probably interested in using LANG).</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>present or absent, defaults to present. If present, sets the locale category to the given value. If absent, removes the locale category from the system file.</dd> 
<dt><b>value</b></dt> 
<dd>The value for the locale category. Defaults to en_US.UTF-8.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Set LANG to en_US.UTF-8
__locale_system LANG
# Same as above, but more explicit
__locale_system LANG --value en_US.UTF-8
# Set category LC_MESSAGES to de_CH.UTF-8
__locale_system LC_MESSAGES --value de_CH.UTF-8
# Remove setting for LC_ALL
__locale_system LC_ALL --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1), <b>cdist-type__locale</b>(7)</p> <h2>AUTHORS</h2>
<pre>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;
Carlos Ortigoza &lt;&lt;carlos.ortigoza--@--ungleich.ch&gt;&gt;
Nico Schottelius &lt;&lt;nico.schottelius--@--ungleich.ch&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2016 Nico Schottelius. Free use of this software is granted under the terms of the GNU General Public License version 3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
