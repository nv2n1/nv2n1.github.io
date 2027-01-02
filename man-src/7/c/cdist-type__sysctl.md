---
title: "cdist-type__sysctl(7)"
name: "cdist-type__sysctl"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__sysctl/"
description: "cdist-type__sysctl – manage sysctl settings"
---

<p>cdist-type__sysctl – manage sysctl settings</p> <h2>DESCRIPTION</h2>
<p>Manages permanent as well as runtime sysctl settings. Permament settings are set by managing entries in /etc/sysctl.conf. Runtime settings are set by directly calling the sysctl executable.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>value</b></dt> 
<dd>The value to set for the given key (object_id)</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__sysctl net.ipv4.ip_forward --value 1
# On some operating systems, e.g. NetBSD, to prevent an error if the
# MIB style name does not exist (e.g. optional kernel components),
# name and value can be separated by `?=`. The same effect can be achieved
# in cdist by appending a `?` to the key:
__sysctl ddb.onpanic? --value -1
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Steven Armstrong. Free use of this software is granted under the terms of the GNU General Public License version 3 or later (GPLv3+).</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
