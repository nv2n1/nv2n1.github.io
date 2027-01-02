---
title: "cdist-type__package_emerge_dependencies(7)"
name: "cdist-type__package_emerge_dependencies"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_emerge_dependencies/"
description: "cdist-type__package_emerge_dependencies – Install dependencies for __package_emerge"
---

<p>cdist-type__package_emerge_dependencies – Install dependencies for __package_emerge</p> <h2>DESCRIPTION</h2>
<p>Portage is usually used on the gentoo distribution to manage packages. This type installs the following tools which are required by __package_emerge to work:</p> <ul> <li>app-portage/flaggie</li> <li>app-portage/gentoolkit</li>
</ul><h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2>
<p>None</p> <h2>EXAMPLES</h2> 
<pre># Ensure app-portage/flaggie and app-portage/gentoolkit are installed
__package_emerge_dependencies
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7), <b>cdist-type__package_emerge</b>(7)</p> <h2>AUTHORS</h2>
<p>Thomas Oettli &lt;&lt;otho--@--sfs.biz&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2013 Thomas Oettli. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
