---
title: "lxpanelctl(1)"
name: "lxpanelctl"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxpanelctl/"
description: "lxpanelctl – controller for lxpanel."
---

<p>lxpanelctl – controller for lxpanel.</p> <h2>SYNOPSIS</h2>
<pre><code>lxpanelctl {command}</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lxpanelctl</b> command.</p>
<p><b>lxpanelctl</b> is a program that controls lxpanel.</p> <h2>COMMANDS</h2>
<p><b>menu</b></p>
<p>Show the system menu.</p>
<p><b>run</b></p>
<p>Show the run dialog.</p>
<p><b>config</b></p>
<p>Show the panel configuration dialog. If more than one panel is configured, it is undefined which panel configuration dialog will be shown.</p>
<p><b>restart</b></p>
<p>Restart lxpanel.</p>
<p><b>exit</b></p>
<p>Exit lxpanel.</p>
<p><b>command </b>[<b>--panel=</b>[<i>N</i>:]<i>edge</i>] <i>plugin</i> <i>command</i></p>
<p>Send a <i>command</i> to a <i>plugin</i>. Optionally monitor number <i>N</i> (in range 1 to 8) and <i>edge</i> (left, right, top or bottom) can be set, otherwise <i>command</i> will be send to first <i>plugin</i> found in any panel.</p> <h2>SEE ALSO</h2>
<p>lxpanel (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by paulliu grandpaul@gmail.com for the Debian system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL-2.</p>
<p>Updated by Andriy Grytsenko (LStranger).</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b></p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 paulliu <br/> Copyright © 2016 LStranger</p>
