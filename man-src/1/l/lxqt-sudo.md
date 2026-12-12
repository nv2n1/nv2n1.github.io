---

title: "lxqt-sudo(1)"
name: "lxqt-sudo"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxqt-sudo/"
description: "lxqt-sudo, lxsu – execute a command as privileged user"
---

<p> <code>lxqt-sudo</code>, <code>lxsu</code> &#8211; execute a command as privileged user</p>
<h2>SYNOPSIS</h2>
<p> <code>lxqt-sudo</code> <i>option</i> [<i>command</i> [<i>arguments</i>]]<br/>
 <code>lxsu</code> [<i>option</i>] [<i>command</i> [<i>arguments</i>]]<br/>
 <code>lxsudo</code> [<i>option</i>] [<i>command</i> [<i>arguments</i>]]</p>
<h2>DESCRIPTION</h2>
<p> <code>lxqt-sudo</code> (and symlinks <code>lxsu</code>, <code>lxsudo</code>) is a graphical QT frontend for plain <code><a href="/docs/linux/man/8-sudo/">sudo</a>(8)</code> or <code><a href="/docs/linux/man/1-su/">su</a>(1)</code> (for requesting optional password in GUI fashion).<br/>
 When invoked it simply spawns child <i>sudo</i> or <i>su</i> process with requested <i>command</i> (and optional <i>arguments</i>). If <i>sudo</i>/<i>su</i> requests user&#8217;s password, the GUI password dialog is shown and (after submit) the password is provided to backend. </p>
<h2>OPTIONS</h2>
<p> <code>option</code> is one of: </p>
<p>&nbsp;&nbsp;-h|&#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Print help. </p>
<p>&nbsp;&nbsp;-v|&#8211;version&nbsp;&nbsp;&nbsp;Print version information. </p>
<p>&nbsp;&nbsp;-s|&#8211;su&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use&nbsp;<i>su</i>&nbsp;as backend&nbsp;(default for&nbsp;<code>lxqt-sudo</code>&nbsp;&amp;&nbsp;<code>lxsudo</code>&nbsp;is&nbsp;<i>sudo</i>, for&nbsp;<code>lxsu</code>&nbsp;is&nbsp;<i>su</i>). </p>
<p>&nbsp;&nbsp;-d|&#8211;sudo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Use&nbsp;<i>sudo</i>&nbsp;as backend&nbsp;(default for&nbsp;<code>lxqt-sudo</code>&nbsp;&amp;&nbsp;<code>lxsudo</code>&nbsp;is&nbsp;<i>sudo</i>, for&nbsp;<code>lxsu</code>&nbsp;is&nbsp;<i>su</i>).</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to <a rel="nofollow" href="https://github.com/lxde/lxqt/issues">https://github.com/lxde/lxqt/issues</a></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/8-sudo/">sudo</a>(8)</code> <code><a href="/docs/linux/man/1-su/">su</a>(1)</code></p>
<h2>AUTHOR</h2>
<p> This manual page was created by <code>Palo Kisa</code> <i>&lt;palo.kisa [at] gmail.com&gt;</i> for <code>LXQt</code> project. </p>
