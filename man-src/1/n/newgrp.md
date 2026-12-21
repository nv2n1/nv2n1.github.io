---

title: "newgrp(1)"
name: "newgrp"
section: "1"
letter: "n"
url: "/docs/linux/man/1-newgrp/"
description: "newgrp – log in to a new group"
---

<p>newgrp – log in to a new group</p> <h2>SYNOPSIS</h2>
<p>newgrp [group [command]]</p><p>newgrp [-c command] [group]</p><h2>DESCRIPTION</h2>
<p><b>newgrp</b> changes the group identification of its caller, analogously to <b><a href="/docs/linux/man/1-login/">login</a></b>(1). The same person remains logged in, and the current directory is unchanged, but calculations of access permissions to files are performed with respect to the new group ID.</p>
<p>If no group is specified, the GID is changed to the login GID.</p>
<p>An optional command can be specified, which is invoked after group change instead of the user’s shell.</p> <h2>OPTIONS</h2>
<p><b>-c</b>, <b>--command</b>=<i>command</i></p>
<p>Pass <i>command</i> to the user’s shell with the <b>-c</b> option.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>FILES</h2>
<p><i>/etc/group</i>, <i>/etc/passwd</i></p> <h2>AUTHORS</h2>
<p>Originally by Michael Haardt. Currently maintained by <i>Peter Orbaek</i> &lt;poe@daimi.aau.dk&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/5-group/">group</a></b>(5)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>newgrp</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
