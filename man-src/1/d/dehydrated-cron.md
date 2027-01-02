---
title: "dehydrated-cron(1)"
name: "dehydrated-cron"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dehydrated-cron/"
description: "dehydrated-cron – dehydrated cronjob for automatic certificate renewal"
---

<p>dehydrated-cron - dehydrated cronjob for automatic certificate renewal</p> <h2>Synopsis</h2>
<pre><code>dehydrated-cron</code></pre><h2>Description</h2>
<p><b>dehydrated</b> is a client for ACME-based Certificate Authorities, such as LetsEncrypt. It can be used to request and obtain TLS certificates from an ACME-based certificate authority.</p>
<p>The <b>dehydrated-cron</b> script runs dehydrated once per day and on system reboot for an automatic certificate renewal.</p>
<p>It uses the dehydrated '--keep-going' option to keep going after encountering an error while creating/renewing multiple certificates. Afterwards it also removes all unused certificates by using the dehydrated '--cleanup-delete' option.</p> <h2>Usage</h2> <h3>Installation</h3>
<pre>sudo ln -s /usr/bin/dehydrated-cron /etc/cron.d/dehydrated</pre>
 <h3>Removal</h3>
<pre>sudo rm -f /etc/cron.d/dehydrated</pre>
 <h2>Files</h2>
<p>The following files are used:</p> <dl> 
<dt><b>/etc/cron.d/dehydrated:</b></dt> 
<dd>cronjob file.</dd> 
<dt><b>/usr/bin/dehydrated-cron:</b></dt> 
<dd>script that gets executed by cron.</dd> 
<dt><b>/var/log/dehydrated/dehydrated.log</b></dt> 
<dd>logfile for dehydrated-cron.</dd>
</dl><h2>See also</h2>
<pre>dehydrated(1),
dehydrated-hook(1),
dehydrated-nsupdate(1).</pre>
 <h2>Homepage</h2>
<p>More information about dehydrated-tools-extra can be found on the homepage (&lt;https://open-infrastructure.net&gt;).</p> <h2>Contact</h2>
<p>Bug reports, feature requests, help, patches, support and everything else are welcome on &lt;https://git.open-infrastructure.net&gt;.</p>
<p>Debian specific bugs can also be reported in the Debian Bug Tracking System (&lt;https://bugs.debian.org&gt;).</p> <h2>Authors</h2>
<p>dehydrated-tools-extra was written by Daniel Baumann &lt;&lt;daniel@debian.org&gt;&gt;.</p>
