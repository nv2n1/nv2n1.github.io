---
title: "mewstunnel(1)"
name: "mewstunnel"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mewstunnel/"
description: "mewstunnel – stunnel wrapper for Mew"
---

<p>mewstunnel – stunnel wrapper for Mew</p> <h2>SYNOPSIS</h2>
<pre><code>mewstunnel [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mewstunnel</b> utility is a wrapper script for using stunnel. This command is necessary for the mew-ssl feature to keep a process of stunnel. The options are for stunnel4 or stunnel. If stunnel4 is installed, it is executed. If stunnel4 is not installed, stunnel is executed. If the MEW_PROG_STUNNEL environment variable is set, it is executed instead.</p>
<p>Note that stunnel 5.x is provided by the stunnel4 package in Debian.</p> <h2>BUGS</h2>
<p>This command is provided by Debian. This command is not integrated in the upstream source.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-stunnel4/">stunnel4</a></b>(8), <b><a href="/docs/linux/man/8-stunnel/">stunnel</a></b>(8)</p>
