---
title: "update-sysfs(8)"
name: "update-sysfs"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-sysfs/"
description: "update-sysfs – Linux sysfs attributes update tool"
---

<p>update-sysfs – Linux sysfs attributes update tool</p> <h2>DESCRIPTION</h2>
<p>This tool update the Linux <b>sysfs</b> attribute values and modify their file mode or owner, usually during the system boot.</p>
<p>Note that this tool and its configuration files are concerned with the <i>/sys</i> filesystem and should not be confused with the <i>/etc/sysctl.conf</i> configuration which is concerned with the <i>/proc/sys</i> filesystem instead.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sysfs.conf</i></dt> 
<dd>The main configuration file. It gets loaded first if readable.</dd> 
<dt><i>/etc/sysfs.d/*.conf</i></dt> 
<dd>The optional configuration fragment files. These get loaded after the main configuration file, if readable, in glob order.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sysfs.conf</b>(5).</p>
