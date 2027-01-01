---
title: "m17n-config(1)"
name: "m17n-config"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m17n-config/"
description: "m17n-config – Print compile/link options of the m17n library -*- coding: utf-8; -*-"
---

<p>m17n-config – Print compile/link options of the m17n library -*- coding: utf-8; -*-</p> <h2>SYNOPSIS</h2>
<pre><code>m17n-config [API-LEVEL ...] [--cflags | --libs | --libtool] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>The shell script m17n-config prints compile and link options for a program that uses the m17n library.</p>
<p>By default, the printed options are for such a program that uses SHELL API of the libray. But, if the first argument is 'CORE', 'GUI', or 'FLT', the options are for a program that uses the corresponding API.</p>
<p>The other arguments are as follows.</p>
<ul> <li>--cflags <br/> Print compile option (e.g. -I/usr/local/include)</li> <li>--libs <br/> Print link option (e.g. -L/usr/local/lib -lm17n)</li> <li>--libtool <br/> Print libtool option (e.g. /usr/local/lib/libm17n.la)</li> <li>--version <br/> Print version number of the m17n library.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
