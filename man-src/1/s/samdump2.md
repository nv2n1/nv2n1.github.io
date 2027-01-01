---

title: "samdump2(1)"
name: "samdump2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samdump2/"
description: "samdump2 – retrieves syskey and extract hashes from Windows 2k/NT/XP/Vista SAM."
---

<p><b>samdump2 -</b> retrieves syskey and extract hashes from Windows 2k/NT/XP/Vista SAM.</p> <h2>SYNOPSIS</h2>
<pre><code>samdump2 [OPTIONS] SYSTEM_FILE SAM_FILE</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>samdump2</b> is designed to dump Windows 2k/NT/XP password hashes from a SAM file, using the syskey bootkey from the system hive.</dt> 
 
<dt><b>-d</b></dt> 
<dd>enable debugging</dd> 
<dt><b>-h</b></dt> 
<dd>display this help</dd> 
<dt><b>-o </b><i>file</i></dt> 
<dd>write output to file</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>samdump2 -o </b><i>out </i><i>/mnt/ntfs/WINDOWS/system32/config/system </i><i>/mnt/ntfs/WINDOWS/system32/config/sam</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by Adam Cecile &lt;gandalf@le-vert.net&gt; for the Debian system (but may be used by others) and modified by Objectif Securite &lt;info@objectif-securite.ch&gt; Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p> <h2>SEE ALSO</h2>
<p><b>ophcrack(1)</b></p>
