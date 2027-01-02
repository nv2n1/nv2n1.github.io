---
title: "uuctl(1)"
name: "uuctl"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uuctl/"
description: "uuctl – Menu for controlling systemd user units."
---

<p><b>uuctl</b> - Menu for controlling systemd user units.</p> <h2>SYNOPSIS</h2>
<pre><code>uuctl [-ah] [menu] [menu args ...]</code></pre><h2>DESCRIPTION</h2>
<p>Utilizing one of dmenu-like apps, presents a menu of user units, then actions to be performed on the selected one.</p>
<p>Supported actions include standard systemctl actions (applicabilty may vary with different units): start, reload, restart, stop, kill, reset-failed, enable, disable, freeze, thaw, mask, unmask.</p>
<p>There are also custom actions: silence, unsilence. These can be used to modify unit's logging behavior by selectively suppressing stdout or stderr writing to journal.</p>
<p>If daemon reload action is detected to be needed, it would be suggested before unit selection.</p> <h2>MENU</h2>
<p>Supported menu apps:</p>

<ul> <li>vicinae</li> <li>walker</li> <li>fuzzel</li> <li>wofi</li> <li>rofi</li> <li>hyprlauncher</li> <li>tofi</li> <li>bemenu</li> <li>wmenu</li> <li>dmenu</li>
</ul>
<p>Menu app is autoselected, but can be specified manually as a single argument.</p>
<p>If more arguments are given, they are used as full menu command line, so a custom menu command not limited to the predefined list may be given. The last argument is expected to be a prompt option (-p or analogous).</p> <h2>OPTIONS</h2>
<table> <tr> <td><b>-a</b>|<b>--all</b></td> <td>Show all units without filtering out uwsm's compositor services.</td> </tr> <tr> <td><b>-h</b>|<b>--help</b></td> <td>Show help and exit</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>uwsm</b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p>
