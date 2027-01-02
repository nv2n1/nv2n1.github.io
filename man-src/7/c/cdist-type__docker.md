---
title: "cdist-type__docker(7)"
name: "cdist-type__docker"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__docker/"
description: "cdist-type__docker – install Docker CE"
---

<p>cdist-type__docker – install Docker CE</p> <h2>DESCRIPTION</h2>
<p>Installs latest Docker Community Edition package.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd> 
<dt><b>version</b></dt> 
<dd>The specific version to install. Defaults to the special value 'latest', meaning the version the package manager will install by default.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Install docker
__docker
# Remove docker
__docker --state absent
# Install specific version
__docker --state present --version 18.03.0.ce
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2016 Steven Armstrong. Free use of this software is granted under the terms of the GNU General Public License version 3 (GPLv3).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
