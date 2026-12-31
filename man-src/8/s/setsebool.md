---
title: "setsebool(8)"
name: "setsebool"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setsebool/"
description: "setsebool – set SELinux boolean value"
---

<p>setsebool – set SELinux boolean value</p>
 <h2>SYNOPSIS</h2>
<pre><code>setsebool [ -PNV ] boolean value | bool1=val1 bool2=val2 ...</code></pre><h2>DESCRIPTION</h2>
<p><b>setsebool</b> sets the current state of a particular SELinux boolean or a list of booleans to a given value. The value may be 1 or true or on to enable the boolean, or 0 or false or off to disable it.</p>
<p>Without the -P option, only the current boolean value is affected; the boot-time default settings are not changed.</p>
<p>If the -P option is given, all pending values are written to the policy file on disk. So they will be persistent across reboots.</p>
<p>If the -N option is given, the policy on disk is not reloaded into the kernel.</p>
<p>If the -V option is given, verbose error messages will be printed from semanage libraries.</p>
 <h2>EXAMPLE</h2>
<pre>Enable container_use_devices boolean (will return to persistent value after reboot)
# setsebool container_use_devices 1
Persistently enable samba_create_home_dirs and samba_enable_home_dirs booleans
# setsebool -P samba_create_home_dirs=on samba_enable_home_dirs=on
</pre> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;. The program was written by Tresys Technology.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-getsebool/">getsebool</a>(8), <a href="/docs/linux/man/8-booleans/">booleans</a>(8), <a href="/docs/linux/man/8-togglesebool/">togglesebool</a>(8), <a href="/docs/linux/man/8-semanage/">semanage</a>(8)</p>
