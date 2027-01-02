---
title: "cdist-type__install_file(7)"
name: "cdist-type__install_file"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_file/"
description: "cdist-type__install_file – Manage files with install command."
---

<p>cdist-type__install_file – Manage files with install command.</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to create files, remove files and set file attributes on the target.</p>
<p>If the file already exists on the target, then if it is a:</p> <dl> 
<dt><b>regular file, and state is:</b></dt> 

</dl> <dl> 
<dt><b>present</b></dt> 
<dd>replace it with the source file if they are not equal</dd> 
<dt><b>exists</b></dt> 
<dd>do nothing</dd>
</dl>
<dl> 
<dt><b>symlink</b></dt> 
<dd>replace it with the source file</dd> 
<dt><b>directory</b></dt> 
<dd>replace it with the source file</dd>
</dl><p>One exception is that when state is pre-exists, an error is raised if the file would have been created otherwise (e.g. it is not present or not a regular file).</p>
<p>In any case, make sure that the file attributes are as specified.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present', 'absent', 'exists' or 'pre-exists', defaults to 'present' where:</dd>
</dl> <dl> 
<dt><b>present</b></dt> 
<dd>the file is exactly the one from source</dd> 
<dt><b>absent</b></dt> 
<dd>the file does not exist</dd> 
<dt><b>exists</b></dt> 
<dd>the file from source but only if it doesn't already exist</dd> 
<dt><b>pre-exists</b></dt> 
<dd>check that the file exists and is a regular file, but do not create or modify it</dd>
</dl>
<dl> 
<dt><b>group</b></dt> 
<dd>Group to chgrp to.</dd> 
<dt><b>mode</b></dt> 
<dd>Unix permissions, suitable for chmod.</dd> 
<dt><b>owner</b></dt> 
<dd>User to chown to.</dd> 
<dt><b>source</b></dt> 
<dd>If supplied, copy this file from the host running cdist to the target. If not supplied, an empty file or directory will be created. If source is '-' (dash), take what was written to stdin as the file content.</dd> 
<dt><b>onchange</b></dt> 
<dd>The code to run if file is modified.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>chgrp &lt;group&gt;</b></dt> 
<dd>Changed group membership</dd> 
<dt><b>chown &lt;owner&gt;</b></dt> 
<dd>Changed owner</dd> 
<dt><b>chmod &lt;mode&gt;</b></dt> 
<dd>Changed mode</dd> 
<dt><b>create</b></dt> 
<dd>Empty file was created (no --source specified)</dd> 
<dt><b>remove</b></dt> 
<dd>File exists, but state is absent, file will be removed by generated code.</dd> 
<dt><b>upload</b></dt> 
<dd>File was uploaded</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Create  /etc/cdist-configured as an empty file
__install_file /etc/cdist-configured
# The same thing
__install_file /etc/cdist-configured --state present
# Use __file from another type
__install_file /etc/issue --source &quot;$__type/files/archlinux&quot; --state present
# Delete existing file
__install_file /etc/cdist-configured --state absent
# Supply some more settings
__install_file /etc/shadow --source &quot;$__type/files/shadow&quot; \
   --owner root --group shadow --mode 0640 \
   --state present
# Provide a default file, but let the user change it
__install_file /home/frodo/.bashrc --source &quot;/etc/skel/.bashrc&quot; \
   --state exists \
   --owner frodo --mode 0600
# Check that the file is present, show an error when it is not
__install_file /etc/somefile --state pre-exists
# Take file content from stdin
__install_file /tmp/whatever --owner root --group root --mode 644 --source - &lt;&lt; DONE
    Here goes the content for /tmp/whatever
DONE
</pre>
<h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2013 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
