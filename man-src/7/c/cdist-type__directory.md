---
title: "cdist-type__directory(7)"
name: "cdist-type__directory"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__directory/"
description: "cdist-type__directory – Manage a directory"
---

<p>cdist-type__directory – Manage a directory</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create or remove directories on the target.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present', 'absent', 'exists' or 'pre-exists', defaults to 'present' where:</dd>
</dl> <dl> 
<dt><b>present</b></dt> 
<dd>the directory exists and the given attributes are set.</dd> 
<dt><b>absent</b></dt> 
<dd>the directory does not exist.</dd> 
<dt><b>exists</b></dt> 
<dd>the directory exists, but its attributes are not altered if it already existed.</dd> 
<dt><b>pre-exists</b></dt> 
<dd>check that the directory exists and is indeed a directory, but do not create or modify it.</dd>
</dl>
<dl> 
<dt><b>group</b></dt> 
<dd>Group to chgrp to.</dd> 
<dt><b>mode</b></dt> 
<dd>Unix permissions, suitable for chmod.</dd> 
<dt><b>owner</b></dt> 
<dd>User to chown to.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>parents</b></dt> 
<dd>Whether to create parents as well (mkdir -p behaviour). Warning: all intermediate directory permissions default to whatever mkdir -p does. <p>Usually this means root:root, 0700.</p> </dd> 
<dt><b>recursive</b></dt> 
<dd>If supplied the chgrp and chown call will run recursively. This does <i>not</i> influence the behaviour of chmod.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>chgrp &lt;group&gt;</b></dt> 
<dd>Changed group membership</dd> 
<dt><b>chown &lt;owner&gt;</b></dt> 
<dd>Changed owner</dd> 
<dt><b>chmod &lt;mode&gt;</b></dt> 
<dd>Changed mode</dd> 
<dt><b>create</b></dt> 
<dd>Empty directory was created</dd> 
<dt><b>remove</b></dt> 
<dd>Directory exists, but state is absent, directory will be removed by generated code.</dd> 
<dt><b>remove non directory</b></dt> 
<dd>Something other than a directory with the same name exists and was removed prior to create.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># A silly example
__directory /tmp/foobar
# Remove a directory
__directory /tmp/foobar --state absent
# Ensure /etc exists correctly
__directory /etc --owner root --group root --mode 0755
# Create nfs service directory, including parents
__directory /home/services/nfs --parents
# Change permissions recursively
__directory /home/services --recursive --owner root --group root
# Setup a temp directory
__directory /local --mode 1777
# Take it all
__directory /home/services/kvm --recursive --parents \
    --owner root --group root --mode 0755 --state present
</pre>
<h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
