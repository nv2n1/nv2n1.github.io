---
title: "targetctl(8)"
name: "targetctl"
section: "8"
letter: "t"
url: "/docs/linux/man/8-targetctl/"
description: "targetctl – Save and restore configuration of kernel target"
---

<p><b>targetctl</b> - Save and restore configuration of kernel target</p> <h2>DESCRIPTION</h2>
<p><b>targetctl</b> is a low-level script to save and restore the configuration of the LIO kernel target, to and from a file in json format. It is not normally meant to be used by end-users directly, but by system init frameworks, or advanced end-users who are generating the configuration file themselves and need a way to load the configuration without relying on the <b>targetcli</b> configuration shell.</p> <h2>USAGE</h2>
<p><b>targetctl</b> must be invoked as root. Exit status will be 0 if successful, or nonzero if an error was encountered.</p>
<p><b>targetctl save [config-file]</b></p>
<p>Saves the current configuration of the kernel target to a file in json format. Since the file may contain cleartext passwords, the file's permissions will be set to only allow root access. If <b>config-file</b> is not supplied, <b>targetctl</b> will use the default file location, <b>/etc/rtslib-fb-target/saveconfig.json.</b></p>
<p><b>targetctl restore [config-file]</b></p>
<p>Removes any existing configuration and replaces it with the configuration described in the file. See <b><a href="/docs/linux/man/5-saveconfig-json/">saveconfig.json</a></b>(5) for more details. If parts of the configuration could not be restored, those parts will be noted in the error output, and the rest of the configuration will still be applied.</p>
<p><b>targetctl clear</b></p>
<p>Removes any existing configuration from the running kernel target.</p>
<p><b>targetctl --help</b></p>
<p>Displays usage information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-targetcli/">targetcli</a></b>(8), <b><a href="/docs/linux/man/8-targetd/">targetd</a></b>(8), <b><a href="/docs/linux/man/5-saveconfig-json/">saveconfig.json</a></b>(5)</p> <h2>FILES</h2>
<p><b>/etc/rtslib-fb-target/saveconfig.json</b></p>
<p><b>/sys/kernel/config/target</b></p> <h2>AUTHOR</h2>
<p>Written by Andy Grover &lt;agrover@redhat.com&gt;. <br/> Man page written by Andy Grover &lt;agrover@redhat.com&gt;.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs via &lt;targetcli-fb-devel@lists.fedorahosted.org&gt; <br/> or &lt;https://github.com/open-iscsi/rtslib-fb/issues&gt;</p>
