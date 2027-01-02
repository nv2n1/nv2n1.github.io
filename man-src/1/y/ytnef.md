---
title: "ytnef(1)"
name: "ytnef"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ytnef/"
description: "ytnef – export files from TNEF archives"
---

<p>ytnef – export files from TNEF archives</p> <h2>SYNOPSIS</h2>
<p>ytnef [+-][afvF] filename [filename [...]]</p><p>ytnef -h</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ytnef</b> program.</p>
<p>This manual page was written for the Debian™ distribution because the original program does not have a manual page.</p>
<p><b>ytnef</b> is a command line utility which allows parsing and extracting the files contained in TNEF attachments, also known as <i>winmail.dat</i> attachments.</p> <h2>OPTIONS</h2>
<p>Option flags are enabled when preceded by minus sign and disabled when preceded by plus sign.</p>
<dl> 
<dt><b>-a</b>|<b>+a</b></dt> 
<dd>Enables/disables saving of intermediate files.</dd> 
<dt><b>-f</b>|<b>+f</b></dt> 
<dd>Enables/disables saving of attachments.</dd> 
<dt><b>-v</b>|<b>+v</b></dt> 
<dd>Enables/disables verbose output. This option can be specified multiple times to increase/decrease the verbosity level of output.</dd> 
<dt><b>-F</b>|<b>+F</b></dt> 
<dd>Enables/disables saving of the message body as RTF.</dd> 
<dt><b>-h</b></dt> 
<dd>Displays a brief help message.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns the number of files which failed to be parsed.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>ytnef -v winmail.dat</dt> 
<dd>Parse <i>winmail.dat</i> with verbose output, don't save files.</dd> 
<dt>ytnef -f . winmail.dat</dt> 
<dd>Parse and save all attachments in <i>winmail.dat</i> to the current directory.</dd> 
<dt>ytnef -F -f . winmail.dat</dt> 
<dd>Parse and save all attachments in <i>winmail.dat</i> to the current directory, also save the message text to a RTF file.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 Ricardo Mones</p>
<p>This manual page was written for the Debian system (but may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in <i>/usr/share/common-licenses/GPL</i>.</p>
