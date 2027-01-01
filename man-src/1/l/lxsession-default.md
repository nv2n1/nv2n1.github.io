---
title: "lxsession-default(1)"
name: "lxsession-default"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxsession-default/"
description: "lxsession-default – Launching default applications set by LXSession"
---

<p>lxsession-default – Launching default applications set by LXSession</p> <h2>SYNOPSIS</h2>
<pre><code>lxsession-default [COMMAND] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>lxsession-default</b> is a wrapper around LXSession D-Bus interface, which launch default applications set by LXsession.</p>
<p>COMMAND is the application you want to launch, and the ones available are define in desktop.conf.examples.</p>
<p>OPTIONS are available if the COMMAND accept it.</p>
<p>Example : To launch file_manager/command set in desktop.conf, use : lxsession-default file_manager</p>
 <h2>AUTHORS</h2>
<p>Julien Lavergne &lt;gilir@ubuntu.com&gt;</p>
<p>Man page written to conform with Debian by Julien Lavergne.</p>
