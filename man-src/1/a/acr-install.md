---
title: "acr-install(1)"
name: "acr-install"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acr-install/"
description: "acr-install – acr wrapper for install program"
---

<p><code>acr-install</code> – acr wrapper for install program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>acr-install</code></td> <td>[<code>-program|script|library|data</code>] [<var>-P plist-file</var>] [<var>source target</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>acr-install is an '/usr/bin/install' program wrapper. The main purpose of it is to bring to the end user some interesting features to install programs, by this way you can create realtime PLISTs of the installed files and directories, and set default permissions by a simple word like '-program'.</p>
<dl> 
<dt><code>--program</code></dt> 
<dd>sets the proper flags to set permissions to install programs.</dd> 
<dt><code>--script</code></dt> 
<dd>sets the proper flags to set permissions to install an script.</dd> 
<dt><code>--library</code></dt> 
<dd>sets the proper flags to set permissions to install libraries.</dd> 
<dt><code>--data</code></dt> 
<dd>sets the proper flags to set permissions to install a data directory or file (like share/ files (images, documentation, etc)</dd> 
<dt><code>--h</code> <code>---help</code></dt> 
<dd>Shows install and install-acr help messages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-install/">install</a>(1) acr(1) amr(1) acr-cat(5) configure.acr(5) configure.amr(5)</p> <h2>AUTHOR</h2>
<p>pancake &lt;pancake@nopcode.org&gt;</p>
