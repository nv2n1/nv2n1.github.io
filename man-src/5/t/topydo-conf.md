---
title: "topydo.conf(5)"
name: "topydo-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-topydo-conf/"
description: "topydo.conf – Configuration files for topydo"
---

<p>topydo.conf – Configuration files for topydo</p> <h3>DESCRIPTION</h3>
<p>The <i>topydo</i> command will attempt to read configuration file information from the following locations:</p>
<p>• <i>/etc/topydo.conf</i> • <i>~/.config/topydo/config</i> • <i>~/.topydo</i> • <i>.topydo</i> (in the current working directory) • <i>topydo.conf</i> (in the current working directoy) • <i>topydo.ini</i> (in the current working directoy)</p>
<p>The files are read in that order, with variables in later files overriding earlier ones.</p>
<p>The configuration sections and variables are documented in <i>/etc/topydo.conf</i> and <i>/usr/share/doc/topydo/Documentation.html</i>.</p> <h3>SEE ALSO</h3>
<p><a href="/docs/linux/man/1-todo-txt/">todo.txt</a>(1), <a href="/docs/linux/man/1-vitodo/">vitodo</a>(1), <a href="/docs/linux/man/1-edittodo/">edittodo</a>(1), <a href="/docs/linux/man/1-listtodo/">listtodo</a>(1), todo.txt-base(8)</p>
