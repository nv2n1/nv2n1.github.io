---
title: "ibus(5)"
name: "ibus"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ibus/"
description: "IBUS – dconf database file for IBus"
---

<p><b>IBUS</b> - dconf database file for IBus</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/dconf/db/ibus</code></pre><h2>DESCRIPTION</h2>
<p>IBus is an Intelligent Input Bus. It is a new input framework for Linux OS. It provides full featured and user friendly input method user interface. It also may help developers to develop input method easily.</p>

<p><b>/etc/dconf/db/ibus</b> is a database file dconf and saves the IBus default settings. It can be generated from /etc/dconf/db/ibus.d/00-upstream-settings by <b>dconf update</b> command with a write privilege in /etc/dconf/db. The saved keys and values can be readed by dconf command.</p>

 <pre>env DCONF_PROFILE=ibus dconf list /desktop/ibus/</pre>  <h2>BUGS</h2>
<p>If you find a bug, please report it at https://github.com/ibus/ibus/issues</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dconf/">dconf</a></b>(1) <b>00-upstream-settings</b>(5)</p>
