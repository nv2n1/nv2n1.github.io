---
title: "lxsession-default-terminal(1)"
name: "lxsession-default-terminal"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxsession-default-terminal/"
description: "lxsession-default-terminal – Launching default terminal set by LXSession"
---

<p>lxsession-default-terminal – Launching default terminal set by LXSession</p> <h2>SYNOPSIS</h2>
<pre><code>lxsession-default-terminal</code></pre><h2>DESCRIPTION</h2>
<p><b>lxsession-default-terminal</b> is a wrapper around LXSession D-Bus interface, which launch default terminal set by LXsession. It's equivalent to lxsession-default terminal, but it can be used if an application can't use lxsesison-default.</p>
<p>Applications launched will be the one define for terminal_manager/command set in desktop.conf.</p>
 <h2>AUTHORS</h2>
<p>Julien Lavergne &lt;gilir@ubuntu.com&gt;</p>
<p>Man page written to conform with Debian by Julien Lavergne.</p>
