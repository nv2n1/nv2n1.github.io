---
title: "proc_config.gz(5)"
name: "proc_config-gz"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_config-gz/"
description: "/proc/config.gz – kernel build configuration"
---

<p>/proc/config.gz – kernel build configuration</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/config.gz</i> (since Linux 2.6)</dt> 
<dd>This file exposes the configuration options that were used to build the currently running kernel, in the same format as they would be shown in the <i>.config</i> file that resulted when configuring the kernel (using <i>make xconfig</i>, <i>make config</i>, or similar). The file contents are compressed; view or search them using <b><a href="/docs/linux/man/1-zcat/">zcat</a></b>(1) and <b><a href="/docs/linux/man/1-zgrep/">zgrep</a></b>(1). As long as no changes have been made to the following file, the contents of <i>/proc/config.gz</i> are the same as those provided by:</dd>
<dd><pre>cat /lib/modules/$(uname -r)/build/.config
    </pre> </dd> 
 
<dd><i>/proc/config.gz</i> is provided only if the kernel is configured with <b>CONFIG_IKCONFIG_PROC</b>.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
