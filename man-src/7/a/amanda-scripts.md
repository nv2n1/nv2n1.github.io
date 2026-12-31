---
title: "amanda-scripts(7)"
name: "amanda-scripts"
section: "7"
letter: "a"
url: "/docs/linux/man/7-amanda-scripts/"
description: "amanda-scripts – Configuring and using the Script API"
---

<p>amanda-scripts – Configuring and using the Script API</p> <h2>DESCRIPTION</h2>
<p>The Script API is a flexible system for invoking user-supplied scripts at various points in the execution of Amanda. This manual page describes the operation and configuration of the API. For help writing Script API scripts, see http://wiki.zmanda.com/index.php/Script_API.</p> <h2>SCRIPTS</h2>
<p>This section lists the scripts included with Amanda, see the individual man page for instructions on using them. For complete How-To information, consult the Amanda wiki at http://wiki.zmanda.com.</p>

<p>•<b><a href="/docs/linux/man/8-amzfs-snapshot/">amzfs-snapshot</a></b>(8), - create/destroy zfs snapshot.</p>

<p>•<b><a href="/docs/linux/man/8-script-email/">script-email</a></b>(8), - send email.</p>
<p>Script properties work just like application properties: they are insensitive to case, and - (dash) and _ (underscore) may be used interchangeably.</p> <h2>SCRIPTS OUTPUT PROPERTY</h2>
<p>A pre-dle-amcheck, pre-dle-estimate or pre-dle-backup executed on the client can output property on stdout that are sent to the application. If the output line matches &quot;PROPERTY str1 str2&quot;, Amanda sets a property called &quot;str1&quot; by the value of &quot;str2&quot;, that property is sent to the application.</p> <h2>SCRIPTS FAILURE (TO ABORT A BACKUP)</h2>
<p>A pre-host-estimate, pre-dle-estimate or pre-dle-backup executed on the client can abort a backup by writing an error message (single line) to STDERR and exit with != 0.</p>
<p>A post-dle-backup executed on the client can make a backup a failure by writing an error message (single line) to STDERR and exit with != 0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Jean-Louis Martineau</b> &lt;martineau@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
