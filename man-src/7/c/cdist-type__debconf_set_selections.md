---
title: "cdist-type__debconf_set_selections(7)"
name: "cdist-type__debconf_set_selections"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__debconf_set_selections/"
description: "cdist-type__debconf_set_selections – Setup debconf selections"
---

<p>cdist-type__debconf_set_selections – Setup debconf selections</p> <h2>DESCRIPTION</h2>
<p>On Debian and alike systems <b><a href="/docs/linux/man/1-debconf-set-selections/">debconf-set-selections</a></b>(1) can be used to setup configuration parameters.</p> <h2>REQUIRED PARAMETERS</h2>
<p>cf. <b>--line</b>.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>file</b></dt> 
<dd>Use the given filename as input for <b><a href="/docs/linux/man/1-debconf-set-selections/">debconf-set-selections</a></b>(1) If filename is <b>-</b>, read from stdin. <p><b>This parameter is deprecated, because it doesn't work with state detection.</b></p> </dd> 
<dt><b>line</b></dt> 
<dd>A line in <b><a href="/docs/linux/man/1-debconf-set-selections/">debconf-set-selections</a></b>(1) compatible format. This parameter can be used multiple times to set multiple options. <p>(This parameter is actually required, but marked optional because the deprecated <b>--file</b> is still accepted.)</p> </dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Setup gitolite's gituser
__debconf_set_selections nslcd --line 'gitolite gitolite/gituser string git'
# Setup configuration for nslcd from a file.
# NB: Multiple lines can be passed to --line, although this can be considered a hack.
__debconf_set_selections nslcd --line &quot;$(cat &quot;${__files:?}/preseed/nslcd.debconf&quot;)&quot;
</pre>
<h2>SEE ALSO</h2> <ul> <li><b>cdist-type__update_alternatives</b>(7)</li> <li><b><a href="/docs/linux/man/1-debconf-set-selections/">debconf-set-selections</a></b>(1)</li>
</ul><h2>AUTHORS</h2>
<pre>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;
Dennis Camera &lt;&lt;dennis.camera--@--ssrq-sds-fds.ch&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2011-2014 Nico Schottelius, 2021 Dennis Camera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
