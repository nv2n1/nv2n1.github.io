---
title: "sfsmount.cfg(5)"
name: "sfsmount-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sfsmount-cfg/"
description: "sfsmount.cfg – configuration file for the sfsmount command"
---

<p>sfsmount.cfg – configuration file for the sfsmount command</p> <h2>SYNTAX</h2>
<p>OPTION,OPTION,OPTION,...</p>
<p>OPTION</p>
<p>PATH</p>
<p>The <b>#</b> character starts comments.</p> <h2>DESCRIPTION</h2>
<p>The <b>sfsmount.cfg</b> file defines the default mountpoint and the default sfsmount specific mount options for the sfsmount command. Options can be either stated in one line as a comma separated list of options, or by giving one option per line. Options not sfsmount specific will be ignored.</p>
<p>The default mount point should be listed on a separate line, giving the full path. Lines starting with the <b>#</b> character are ignored.</p> <h3>EXAMPLES</h3> <pre>#
# Default Options
#
sfsmaster=192.168.1.1
sfspassword=changeme
#
# Default mount point
#
/mnt/saunafs</pre> <h3>REPORTING BUGS</h3>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h3>COPYRIGHT</h3>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmount(1) saunafs(7)</p>
