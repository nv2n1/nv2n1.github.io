---
title: "shorewall6-modules(5)"
name: "shorewall6-modules"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-modules/"
description: "modules – Shorewall file"
---

<p>modules – Shorewall file</p> <h2>SYNOPSIS</h2>
<p>/usr/share/shorewall[6]/modules</p><p>/usr/share/shorewall[6]/helpers</p><h2>DESCRIPTION</h2>
<p>These files specify which kernel modules Shorewall will load before trying to determine your iptables/kernel's capabilities.</p>
<p>The modules file is used when LOAD_HELPERS_ONLY=No in <b>shorewall.conf</b>[1](8); the helpers file is used when LOAD_HELPERS_ONLY=Yes</p>

<p><br/>
<b>Important</b>
</p><p>Beginning with Shorewall 5.2.3, the LOAD_HELPERS_ONLY option has been removed and the behavior is the same as if LOAD_HELPERS_ONLY=Yes was specified.</p>
 <p>Each record in the files has the following format:</p>
<p><b>loadmodule</b> <i>modulename</i> [<i>moduleoption</i>...]</p>
<p>The <i>modulename</i> names a kernel module (without suffix). Shorewall will search for modules based on your MODULESDIR setting in <b>shorewall.conf</b>[1](8). The <i>moduleoption</i>s are passed to modprobe (if installed) or to insmod.</p>
<p>The /usr/share/shorewall/modules file contains a large number of modules. Users are encouraged to copy the file to /etc/shorewall/modules and modify the copy to load only the modules required or to use LOAD_HELPERS_ONLY=Yes..if n .sp</p>
<p><br/>
<b>Note</b>
</p><p>If you build monolithic kernels and have not installed module-init-tools, then create an empty /etc/shorewall/modules file; that will prevent Shorewall from trying to load modules at all.</p>
 <h2>EXAMPLE</h2>
<p>loadmodule ip_conntrack_ftp ports=21,221</p> <h2>FILES</h2>
<p>/usr/share/shorewall/modules</p>
<p>/usr/share/shorewall/helpers</p>
<p>/etc/shorewall/modules</p>
<p>/etc/shorewall/helpers</p>
<p>/usr/share/shorewall6/modules</p>
<p>/usr/share/shorewall6/helpers</p>
<p>/etc/shorewall6/modules</p>
<p>/etc/shorewall6/helpers</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
