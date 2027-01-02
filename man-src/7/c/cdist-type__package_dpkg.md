---
title: "cdist-type__package_dpkg(7)"
name: "cdist-type__package_dpkg"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_dpkg/"
description: "cdist-type__package_dpkg – Manage packages with dpkg"
---

<p>cdist-type__package_dpkg – Manage packages with dpkg</p> <h2>DESCRIPTION</h2>
<p>This type is used on Debian and variants (like Ubuntu) to install packages that are provided locally as *.deb files.</p>
<p>The object given to this type must be the name of the deb package. The filename of the deb package has to follow Debian naming conventions, i.e. <i>${binary:Package}_${Version}_${Architecture}.deb</i> (see <i><a href="/docs/linux/man/1-dpkg-query/">dpkg-query</a>(1)</i> for details).</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd><i>present</i> or <i>absent</i>, defaults to <i>present</i>.</dd>
</dl><h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>path to the *.deb package</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>purge-if-absent</b></dt> 
<dd>If this parameter is given when state is <i>absent</i>, the package is purged from the system (using <i>--purge</i>).</dd>
</dl><h2>EXPLORER</h2> <dl> 
<dt><b>pkg_state</b></dt> 
<dd>Returns the full package name if package is installed, empty otherwise.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>installed</b></dt> 
<dd>The deb-file was installed.</dd> 
<dt><b>removed (--remove)</b></dt> 
<dd>The package was removed, keeping config.</dd> 
<dt><b>removed (--purge)</b></dt> 
<dd>The package was removed including config (purged).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install foo and bar packages
__package_dpkg foo_0.1_all.deb --source /tmp/foo_0.1_all.deb
__package_dpkg bar_1.4.deb --source $__type/files/bar_1.4.deb
# uninstall baz:
__package_dpkg baz_1.4_amd64.deb \
    --source $__type/files/baz_1.4_amd64.deb \
    --state &quot;absent&quot;
# uninstall baz and also purge config-files:
__package_dpkg baz_1.4_amd64.deb \
    --source $__type/files/baz_1.4_amd64.deb \
    --purge-if-absent \
    --state &quot;absent&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7), <b><a href="/docs/linux/man/1-dpkg-query/">dpkg-query</a></b>(1)</p> <h2>AUTHORS</h2>
<pre>Tomas Pospisek &lt;&lt;tpo_deb--@--sourcepole.ch&gt;&gt;
Thomas Eckert &lt;&lt;tom--@--it-eckert.de&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2013 Tomas Pospisek. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. This type is based on __package_apt.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
