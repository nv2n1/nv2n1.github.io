---
title: "oar_phoenix(8)"
name: "oar_phoenix"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oar_phoenix/"
description: "oar_phoenix – Check and automatically reboot Suspected nodes."
---

<p>oar_phoenix – Check and automatically reboot Suspected nodes.</p> <h2>SYNOPSIS</h2>
<pre><code>oar_phoenix</code></pre><h2>DESCRIPTION</h2>
<p>This script check and automatically reboot Suspected nodes. This script is intended to be started periodically from cron.</p> <h2>EXAMPLES</h2>
<p>You can add into the crontab:</p>

<pre> */10 * * * *       root /usr/sbin/oar_phoenix
</pre>
