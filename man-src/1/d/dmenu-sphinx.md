---
title: "dmenu-sphinx(1)"
name: "dmenu-sphinx"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmenu-sphinx/"
description: "dmenu-sphinx – dmenu-frontend for retrieving and inserting passwords from sphinx(1) into X11 applications"
---

<p>dmenu-sphinx – dmenu-frontend for retrieving and inserting passwords from sphinx(1) into X11 applications</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>dmenu-sphinx [username] [hostname]
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>dmenu-sphinx provides an interactive interface for retrieving SPHINX passwords and automatically typing them into X11 applications. It uses <a href="/docs/linux/man/1-dmenu/">dmenu</a>(1) to present hostname selection menus and builds on type-pwd(1) for password entry.</p>
<p>The tool first displays cached hostnames from previous usage. If multiple usernames exist for the selected hostname, it presents a username selection menu. Otherwise, it proceeds directly to password generation. Finally, it invokes type-pwd(1) to type the password into the focused application.</p>
<p>The hostname history is cached in the file ~/.sphinx-hosts.</p> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>sphinx(1), type-pwd(1), exec-on-click(1), getpwd(1)</p>
