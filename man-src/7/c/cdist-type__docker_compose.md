---
title: "cdist-type__docker_compose(7)"
name: "cdist-type__docker_compose"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__docker_compose/"
description: "cdist-type__docker_compose – install docker-compose"
---

<p>cdist-type__docker_compose – install docker-compose</p> <h2>DESCRIPTION</h2>
<p>Installs docker-compose package. State 'absent' will not remove docker binary itself, only docker-compose binary will be removed</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>version</b></dt> 
<dd>Define docker_compose version, defaults to &quot;1.9.0&quot;</dd> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Install docker-compose
__docker_compose
# Install version 1.9.0-rc4
__docker_compose --version 1.9.0-rc4
# Remove docker-compose
__docker_compose --state absent
</pre>
<h2>AUTHORS</h2>
<p>Dominique Roux &lt;&lt;dominique.roux--@--ungleich.ch&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2016 Dominique Roux. Free use of this software is granted under the terms of the GNU General Public License version 3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
