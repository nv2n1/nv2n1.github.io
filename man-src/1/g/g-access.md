---
title: "g.access(1)"
name: "g-access"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-access/"
description: "g.access – Controls access to the current mapset for other users on the system. If no option given, prints current status."
---

<p><i></i><b>g.access</b> - Controls access to the current mapset for other users on the system. <br/> If no option given, prints current status.</p> <h2>KEYWORDS</h2>
<p>general, map management, permission</p> <h2>SYNOPSIS</h2>
<p>g.access g.access --help g.access [group=string] [other=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>group</b>=<i>string</i></dt> 
<dd>Access for group <br/> Options: <i>grant, revoke</i></dd> 
<dt><b>other</b>=<i>string</i></dt> 
<dd>Access for others <br/> Options: <i>grant, revoke</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>This program allows the user to control access to the current mapset. Normally, any user can read data from any GRASS mapset. But sometimes it is desirable to prohibit access to certain sensitive data. The <i>g.access</i> command allows a user to restrict read and execute access to the current mapset (see UNIX <i>chmod</i> command). <i>g.access</i> will not modify write access to the current mapset.</p>
<p>The user may, for example, allow only users in the same UNIX group to read data files in the mapset, or restrict the mapset to personal use only.</p> <h2>NOTES</h2>
<p>Under GRASS, access to the mapset PERMANENT must be open to all users. This is because GRASS looks for the user’s default geographic region definition settings and the project TITLE in files that are stored under the PERMANENT mapset directory. The <i>g.access</i> command, therefore, will not allow you to restrict access to the PERMANENT mapset.</p>
<p>The <i>g.mapsets</i> command isn’t smart enough to tell if access to a specified mapset is restricted, and the user is therefore allowed to include the names of restricted mapsets in his search path. However, the data in a restricted mapset is still protected; any attempts to look for or use data in a restricted mapset will fail. The user will simply not see any data listed for a restricted mapset.</p>
<p>UNIX filesystem access controls and <i>g.access</i> actions are not supported by MS-Windows.</p> <h2>SEE ALSO</h2>
<p>UNIX manual entries for <i><a href="/docs/linux/man/1-chmod/">chmod</a>(1)</i> and <i><a href="/docs/linux/man/5-group/">group</a>(5)</i> <br/> <i>g.mapsets</i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: g.access source code (history)</p>
<p>Latest change: Monday Jun 23 19:12:04 2025 in commit: d81912adf765c7e86d579395eefe75182f08c185</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
