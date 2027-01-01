---
title: "rpm-plugin-prioreset(8)"
name: "rpm-plugin-prioreset"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpm-plugin-prioreset/"
description: "rpm-plugin-prioreset – Plugin for the RPM Package Manager to fix issues with priorities of daemons on SysV init"
---

<p>rpm-plugin-prioreset – Plugin for the RPM Package Manager to fix issues with priorities of daemons on SysV init</p> <h2>DESCRIPTION</h2>
<p>In general scriptlets run with the same priority as <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) itself. However on legacy SysV init systems, properties of the parent process can be inherited by the actual daemons on restart. As a result daemons may end up with unwanted nice or ionice values. This plugin resets the scriptlet process priorities after forking, and can be used to counter that effect. Should not be used with <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) because it's not needed there, and the effect is counter-productive.</p> <h2>CONFIGURATION</h2>
<p>There are currently no options for this plugin in particular. See <b>rpm-plugins</b>(8) on how to control plugins in general.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-plugins</b>(8)</p>
