---
title: "cdist-type__acl(7)"
name: "cdist-type__acl"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__acl/"
description: "cdist-type__acl – Set ACL entries"
---

<p>cdist-type__acl – Set ACL entries</p> <h2>DESCRIPTION</h2>
<p>Fully supported and tested on Linux (ext4 filesystem), partial support for FreeBSD.</p>
<p>See <b>setfacl</b> and <b>acl</b> manpages for more details.</p>
<p>One of <b>--entry</b> or <b>--source</b> must be used.</p> <h2>OPTIONAL MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>entry</b></dt> 
<dd>Set ACL entry following <b>getfacl</b> output syntax. Must be used if <b>--source</b> is not used.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>Read ACL entries from stdin or file. Ordering of entries is not important. When reading from file, comments and empty lines are ignored. Must be used if <b>--entry</b> is not used.</dd> 
<dt><b>file</b></dt> 
<dd>Create/change file with <b>__file</b> using <b>user:group:mode</b> pattern.</dd> 
<dt><b>directory</b></dt> 
<dd>Create/change directory with <b>__directory</b> using <b>user:group:mode</b> pattern.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>default</b></dt> 
<dd>Set all ACL entries as default too. Only directories can have default ACLs. Setting default ACL in FreeBSD is currently not supported.</dd> 
<dt><b>recursive</b></dt> 
<dd>Make <b>setfacl</b> recursive (Linux only), but not <b>getfacl</b> in explorer.</dd> 
<dt><b>remove</b></dt> 
<dd>Remove undefined ACL entries. <b>mask</b> and <b>other</b> entries can't be removed, but only changed.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__acl /srv/project \
    --default \
    --recursive \
    --remove \
    --entry user:alice:rwx \
    --entry user:bob:r-x \
    --entry group:project-group:rwx \
    --entry group:some-other-group:r-x \
    --entry mask::r-x \
    --entry other::r-x
# give Alice read-only access to subdir,
# but don't allow her to see parent content.
__acl /srv/project2 \
    --remove \
    --entry default:group:secret-project:rwx \
    --entry group:secret-project:rwx \
    --entry user:alice:--x
__acl /srv/project2/subdir \
    --default \
    --remove \
    --entry group:secret-project:rwx \
    --entry user:alice:r-x
# read acl from stdin
echo 'user:alice:rwx' \
    | __acl /path/to/directory --source -
# create/change directory too
__acl /path/to/directory \
    --default \
    --remove \
    --directory root:root:770 \
    --entry user:nobody:rwx
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
