---
title: "amavisd-new-cronjob(8)"
name: "amavisd-new-cronjob"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amavisd-new-cronjob/"
description: "amavisd-new-cronjob – Cronjobs for the Debian amavisd-new package"
---

<p>amavisd-new-cronjob – Cronjobs for the Debian amavisd-new package</p> <h2>SYNOPSIS</h2>
<pre><code>amavisd-new-cronjob sa-sync | sa-clean</code></pre><h2>DESCRIPTION</h2>
<p><b>amavisd-new-cronjob</b> is a helper script that contains the cron job routines used by the amavisd-new Debian package. It exists to help deployment in high-security environments, such as SE-Linux.</p>
<p>This helper script is called by entries in the system crontab directories, as usual.</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/amavisd-new/*</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Henrique de Moraes Holschuh &lt;hmh@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
