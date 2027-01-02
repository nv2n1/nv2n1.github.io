---
title: "cdist-type__xymon_config(7)"
name: "cdist-type__xymon_config"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__xymon_config/"
description: "cdist-type__xymon_config – Deploy a Xymon configuration-directory"
---

<p>cdist-type__xymon_config – Deploy a Xymon configuration-directory</p> <h2>DESCRIPTION</h2>
<p>This cdist type deploys a full Xymon configuration directory from the files-dir to the host. This type requires an installed Xymon server, e.g. deployed by <i>__xymon_server</i>.</p>
<p>WARNING: This type _replaces_ the <i>/etc/xymon/</i>-directory! The previous contents is replaced/deleted!</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>confdir</b></dt> 
<dd>The directory in <i>./files/</i> that contains the <i>/etc/xymon/</i>-content to be deployed.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>owner</b></dt> 
<dd>passed as-is as <i>--owner</i> to <i>__rsync</i></dd> 
<dt><b>group</b></dt> 
<dd>passed as-is as <i>--group</i> to <i>__rsync</i></dd>
</dl><h2>OPTIONAL MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>rsync-opts</b></dt> 
<dd>identical to __rsync type, only <i>--</i>-options are supported</dd>
</dl><h2>REQUIRED FILES</h2>
<p>The directory specified by <i>confdir</i> has to contain a valid xymon-configuration (<i>/etc/xymon/</i>) _plus_ the <i>ext/</i>-directory that normally resides in <i>/usr/lib/xymon/server/</i>.</p> <h2>EXAMPLES</h2> 
<pre>__xymon_config --confdir=xymon.example.com
# this will replace /etc/xymon/ on the target host with
# the contents from __xymon_config/files/xymon.example.com/
## the same but set ownership to `xymon:xymon` and exclude
## the `netrc`-file:
__xymon_config --confdir=xymon.example.com \
   --owner xymon --group xymon \
   --rsync-opts &quot;exclude=netrc&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist__xymon_server</b>(7), <b>cdist__rsync</b>(7), <b>xymon</b>(7)</p> <h2>AUTHORS</h2>
<p>Thomas Eckert &lt;&lt;tom--@--it-eckert.de&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018-2019 Thomas Eckert. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
