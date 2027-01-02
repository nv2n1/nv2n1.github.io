---
title: "cdist-type__pacman_conf(7)"
name: "cdist-type__pacman_conf"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__pacman_conf/"
description: "cdist-type__pacman_conf – Manage pacman configuration"
---

<p>cdist-type__pacman_conf – Manage pacman configuration</p> <h2>DESCRIPTION</h2>
<p>The type allows you to configure options section, add or delete repositories and manage mirrorlists</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>section</b></dt> 
<dd>'options' for configure options section <p>Otherwise it specifies a repository or a plain file</p> </dd> 
<dt><b>key</b></dt> 
<dd>Specifies the key which will be set <p>If section = 'options' or file is not set the key will be checked against available keys from pacman.conf</p> </dd> 
<dt><b>value</b></dt> 
<dd>Specifies the value which will be set against the key</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd> 
<dt><b>file</b></dt> 
<dd>Specifies the filename. <p>The managed file will be named like 'plain_file_filename'</p> <p>If supplied the key will not be checked.</p> </dd>
</dl><h2>EXAMPLES</h2> 
<pre># Manage options section in pacman.conf
__pacman_conf options_Architecture --section options --key Architecture --value auto
# Add new repository
__pacman_conf localrepo_Server --section localrepo --key Server --value &quot;file:///var/cache/pacman/pkg&quot;
# Add mirror to a mirrorlist
__pacman_conf customlist_Server --file customlist --section customlist --key Server\
    --value &quot;file:///var/cache/pacman/pkg&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep/">grep</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Dominique Roux &lt;&lt;dominique.roux4@gmail.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Dominique Roux. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
