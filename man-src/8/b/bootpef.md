---
title: "bootpef(8)"
name: "bootpef"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bootpef/"
description: "bootpef – BOOTP Extension File compiler"
---

<p>bootpef – BOOTP Extension File compiler</p> <h2>SYNOPSIS</h2>
<pre><code>bootpef [ -c chdir ] [ -d debug-level ] [-f config-file ] [ client-name [...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>bootpef</b> builds the <i>Extension Path</i> files described by RFC 1497 (tag 18). If any <i>client-name</i> arguments are specified, then <i>bootpef</i> compiles the extension files for only those clients.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b><i> chdir-path</i></dt> 
<dd>Sets the current directory used by <i>bootpef</i> while creating extension files. This is useful when the extension file names are specified as relative pathnames, and <i>bootpef</i> needs to use the same current directory as the TFTP server (typically <i>/tftpboot</i>).</dd> 
<dt><b>-d</b><i> debug-level</i></dt> 
<dd>Sets the <i>debug-level</i> variable that controls the amount of debugging messages generated. For example, -d4 or -d 4 will set the debugging level to 4.</dd> 
<dt><b>-f</b><i> config-file</i></dt> 
<dd>Set the name of the config file that specifies the option data to be sent to each client.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>bootpd</b>(8), <b>tftpd</b>(8)</p> <h2>REFERENCES</h2>
<dl> 
<dt>RFC951</dt> 
<dd>BOOTSTRAP PROTOCOL (BOOTP)</dd> 
<dt>RFC1497</dt> 
<dd>BOOTP Vendor Information Extensions   </dd>
</dl>
