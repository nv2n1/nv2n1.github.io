---
title: "autosupport(8)"
name: "autosupport"
section: "8"
letter: "a"
url: "/docs/linux/man/8-autosupport/"
description: "autosupport – interactive script to provide Digium[tm]'s support with information"
---

<p><b>autosupport</b> – interactive script to provide Digium[tm]'s support with information</p> <h2>SYNOPSIS</h2>
<pre><code>autosupport [OPTION] [prefix]</code></pre><h2>DESCRIPTION</h2>
<p><b>autosupport</b> is a script that is normally run by a user contacting Digium's Technical Support to automate gathering support information. It will probe the system for some run-time and system information, and generate a backup of Asterisk related configuration. An optional parameter for a prefix may be specified which is typically used to specify a Digium Technical Support Ticket ID.</p>
<p>The script requires root privileges to run, and writes all output in the home directory of the user running the script. For the purposes of this document, this will be referred to as /root/ henceforth.</p>
<p>The system information is written to /root/digiuminfo.txt and the backup of configuration (and the system information file) are written to a tarball in /root/ with a base name of digium-info. A Date Stamp will be appended, and if specified the optional parameter will be a prefix. The tarball at least is expected to be attached to a support ticket with Digium.</p>
 <h2>OPTIONS</h2> <h3>Arguments:</h3>
<dl> 
<dt><b>prefix</b></dt> 
<dd>Used to prefix the file names. Typically a Digium Technical Support Ticket ID</dd>
</dl> <h3>Options:</h3>
<dl> 
<dt><b>-n, --non-interactive</b></dt> 
<dd>Run without requiring user input</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show help about options</dd>
</dl> <h2>FILES</h2>
<p><b>/root/digiuminfo.txt</b> <br/> <b>/root/digium-info_YYYYMMDD.tar.gz</b></p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-asterisk/">asterisk</a>(8)</p>
 <h2>AUTHOR</h2>
<p>autosupport was written by John Bigelow &lt;support@digium.com&gt; in conjunction with Charles Moye and Trey Blancher. This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt; and updated by Charles Moye. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
