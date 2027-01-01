---
title: "rpm-plugin-fapolicyd(8)"
name: "rpm-plugin-fapolicyd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpm-plugin-fapolicyd/"
description: "rpm-plugin-fapolicyd – Fapolicyd plugin for the RPM Package Manager"
---

<p>rpm-plugin-fapolicyd – Fapolicyd plugin for the RPM Package Manager</p> <h2>DESCRIPTION</h2>
<p>The plugin gathers metadata of currently installed files. It sends the information about files and about ongoing rpm transaction to the fapolicyd daemon. The information is written to Linux pipe which is placed in <i>/var/run/fapolicyd/fapolicyd.fifo</i>.</p> <h2>CONFIGURATION</h2>
<p>There are currently no options for this plugin in particular. See <b>rpm-plugins</b>(8) on how to control plugins in general.</p> <h2>SEE ALSO</h2>
<p><b>fapolicyd</b>(8), <b>rpm-plugins</b>(8)</p>
