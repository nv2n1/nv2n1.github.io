---
title: "cdist-type__sensible_editor(7)"
name: "cdist-type__sensible_editor"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__sensible_editor/"
description: "cdist-type__sensible_editor – Select the sensible-editor"
---

<p>cdist-type__sensible_editor – Select the sensible-editor</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to select the <b>sensible-editor</b> for a given user.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>editor</b></dt> 
<dd>Name or path of the editor to be selected. On systems other than Debian derivatives an absolute path is required.</dd>
</dl> <p>It is permissible to omit this parameter if --state is absent.</p><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present', 'absent', or 'exists'. Defaults to 'present', where:</dd>
</dl> <dl> 
<dt><b>present</b></dt> 
<dd>the sensible-editor is exactly what is specified in --editor.</dd> 
<dt><b>absent</b></dt> 
<dd>no sensible-editor configuration is present.</dd> 
<dt><b>exists</b></dt> 
<dd>the sensible-editor will be set to what is specified in --editor, unless there already is a configuration on the target system.</dd>
</dl>
<h2>EXAMPLES</h2> 
<pre>__sensible_editor root --editor /bin/ed  # ed(1) is the standard
__sensible_editor noob --editor nano
</pre>
<h2>LIMITATIONS</h2>
<p>This type depends upon the <b><a href="/docs/linux/man/1-sensible-editor/">sensible-editor</a></b>(1) script which is part of the sensible-utils package.</p> <dl> 
<dt><b>Therefore, the following operating systems are supported:</b></dt> 

</dl> <ul> <li>Debian 8 (jessie) or later</li> <li>Devuan</li> <li>Ubuntu 8.10 (intrepid) or later</li> <li>RHEL/CentOS 7 or later (EPEL repo required)</li> <li>Fedora 21 or later</li>
</ul>
<p>Note: on old versions of Ubuntu the sensible-* utils are part of the debianutils package.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-select-editor/">select-editor</a></b>(1), <b><a href="/docs/linux/man/1-sensible-editor/">sensible-editor</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Dennis Camera &lt;&lt;dennis.camera--@--ssrq-sds-fds.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2019 Dennis Camera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
