---
title: "ipsec-_stackmanager(8)"
name: "ipsec-_stackmanager"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-_stackmanager/"
description: "ipsec-_stackmanager – internal script to bring up kernel components for Libreswan"
---

<p>ipsec-_stackmanager – internal script to bring up kernel components for Libreswan</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec _stackmanager {start | stop}</code></pre><h2>DESCRIPTION</h2>
<p><b>ipsec _stackmanager</b> is called from within the init sub-system (systemd, upstart, sysv initscripts) to bring up the Libreswan kernel component as configured via the <i>protostack=</i> option in the <i>ipsec.conf</i> configuration file.</p>
<p>This involves loading and optionally unloading of the required kernel modules. Because the Linux kernel cannot autodetect most crypto related drivers on-demand, _stackmanager handles loading the modules for the specific IPsec stack.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8), <b>ipsec.conf</b>(5), <b><a href="/docs/linux/man/8-ipsec/">ipsec</a></b>(8), <b><a href="/docs/linux/man/8-pluto/">pluto</a></b>(8)</p> <h2>HISTORY</h2>
<p>This script was introduced in Libreswan. On the older Openswan systems, this functionality was split over various script files such as ipsec _startnetkey, ipsec _startklips, ipsec _realsetup and ipsec setup. Man page written for the Libreswan project &lt;<b>https://libreswan.org/</b>&gt; by Paul Wouters.</p> <h2>AUTHOR</h2>
<p>Paul Wouters</p>
