---
title: "cdist-type__apt_source(7)"
name: "cdist-type__apt_source"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__apt_source/"
description: "cdist-type__apt_source – Manage apt sources"
---

<p>cdist-type__apt_source – Manage apt sources</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to manage apt sources. It invokes index update internally when needed so call of index updating type is not needed.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>uri</b></dt> 
<dd>the uri to the apt repository</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>arch</b></dt> 
<dd>set this if you need to force and specific arch (ubuntu specific)</dd> 
<dt><b>signed-by</b></dt> 
<dd>provide a GPG key fingerprint or keyring path for signature checks</dd> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd> 
<dt><b>distribution</b></dt> 
<dd>the distribution codename to use. Defaults to DISTRIB_CODENAME from the targets /etc/lsb-release</dd> 
<dt><b>component</b></dt> 
<dd>space delimited list of components to enable. Defaults to an empty string.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>include-src</b></dt> 
<dd>include deb-src entries</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__apt_source rabbitmq \
   --uri http://www.rabbitmq.com/debian/ \
   --distribution testing \
   --component main \
   --include-src \
   --state present
__apt_source canonical_partner \
   --uri http://archive.canonical.com/ \
   --component partner --state present
__apt_source goaccess \
   --uri http://deb.goaccess.io/ \
   --component main \
   --signed-by C03B48887D5E56B046715D3297BD1A0133449C3D
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2018 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
