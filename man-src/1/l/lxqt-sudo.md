---

title: "lxqt-sudo(1)"
name: "lxqt-sudo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxqt-sudo/"
description: "lxqt-sudo, lxsu, lxdoas – execute a command as privileged user"
---

<p><b>lxqt-sudo</b>, <b>lxsu</b>, <b>lxdoas</b> - execute a command as privileged user</p> <h2>SYNOPSIS</h2>
<pre><code>lxqt-sudo option [command [arguments]]
lxsu [option] [command [arguments]]
lxsudo [option] [command [arguments]]
lxdoas [option] [command [arguments]]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxqt-sudo</b> (and symlinks <b>lxsu</b>, <b>lxsudo</b>, <b>lxdoas</b>) is a graphical QT frontend for plain <b><a href="/docs/linux/man/8-sudo/">sudo</a>(8)</b>, <b><a href="/docs/linux/man/1-su/">su</a>(1)</b> or <b>doas(1)</b> (for requesting optional password in GUI fashion). <br/> When invoked it simply spawns child <i>sudo</i>, <i>su</i> or <i>doas</i> process with requested <i>command</i> (and optional <i>arguments</i>). If <i>sudo</i>/<i>su</i>/<i>doas</i> requests user's password, the GUI password dialog is shown and (after submit) the password is provided to backend.</p> <h2>OPTIONS</h2>
<p><b>option</b> is one of: <br/> -h|--help Print help. <br/> -v|--version Print version information. <br/> -q|--quiet Make <b>lxqt-sudo</b> less verbose. <br/> -s|--su Use <i>su</i> as backend (default for <b>lxqt-sudo</b> &amp; <b>lxsudo</b> is <i>sudo</i>, for <b>lxsu</b> <i>su</i>, for <b>lxdoas</b> <i>doas</i>). <br/> -d|--sudo Use <i>sudo</i> as backend (default for <b>lxqt-sudo</b> &amp; <b>lxsudo</b> is <i>sudo</i>, for <b>lxsu</b> <i>su</i>, for <b>lxdoas</b> <i>doas</i>). <br/> -a|--doas Use <i>doas</i> as backend (default for <b>lxqt-sudo</b> &amp; <b>lxsudo</b> is <i>sudo</i>, for <b>lxsu</b> <i>su</i>, for <b>lxdoas</b> <i>doas</i>).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/lxqt/lxqt/issues</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sudo/">sudo</a>(8)</b> <b><a href="/docs/linux/man/1-su/">su</a>(1)</b> <b>doas(1)</b></p> <h2>AUTHOR</h2>
<p>This manual page was created by <b>Palo Kisa</b> <i>&lt;palo.kisa@gmail.com&gt;</i> for <b>LXQt</b> project.</p>
