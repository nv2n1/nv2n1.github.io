---
title: "cdist-type__package_pip(7)"
name: "cdist-type__package_pip"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__package_pip/"
description: "cdist-type__package_pip – Manage packages with pip"
---

<p>cdist-type__package_pip – Manage packages with pip</p> <h2>DESCRIPTION</h2>
<p>Pip is used in Python environments to install packages. It is also included in the python virtualenv environment.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>If supplied, use the name and not the object id as the package name.</dd> 
<dt><b>extra</b></dt> 
<dd>Extra optional dependencies which should be installed along the selected package. Can be specified multiple times. Multiple extras can be passed in one <i>--extra</i> as a comma-separated list. <p>Extra optional dependencies will be installed even when the base package is already installed. Notice that the type will not remove installed extras that are not explicitly named for the type because pip does not offer a management for orphaned packages and they may be used by other packages.</p> </dd> 
<dt><b>pip</b></dt> 
<dd>Instead of using pip from PATH, use the specific pip path.</dd> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>runas</b></dt> 
<dd>Run pip as specified user. By default it runs as root.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Install a package
__package_pip pyro --state present
# Use pip in a virtualenv located at /root/shinken_virtualenv
__package_pip pyro --state present --pip /root/shinken_virtualenv/bin/pip
# Use pip in a virtualenv located at /foo/shinken_virtualenv as user foo
__package_pip pyro --state present --pip /foo/shinken_virtualenv/bin/pip --runas foo
# Install package with optional dependencies
__package_pip mautrix-telegram --extra speedups --extra webp_convert --extra hq_thumbnails
# the extras can also be specified comma-separated
__package_pip mautrix-telegram --extra speedups,webp_convert,hq_thumbnails --extra postgres
# or take all extras
__package_pip mautrix-telegram --extra all
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__package</b>(7)</p> <h2>AUTHORS</h2>
<pre>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;
Matthias Stecher &lt;&lt;matthiasstecher--@--gmx.de&gt;&gt;</pre>
 <h2>COPYING</h2>
<p>Copyright (C) 2012 Nico Schottelius, 2021 Matthias Stecher. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
