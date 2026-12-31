---
title: "00-upstream-settings(5)"
name: "00-upstream-settings"
section: "5"
letter: "0"
url: "/docs/linux/man/5-00-upstream-settings/"
description: "00-upstream-settings – dconf configuration file"
---

<p><b>00-upstream-settings</b> - dconf configuration file</p>
 <h2>SYNOPSIS</h2>
<pre><code>/etc/dconf/db/ibus.d/00-upstream-settings</code></pre><h2>DESCRIPTION</h2>
<p>IBus is an Intelligent Input Bus. It is a new input framework for Linux OS. It provides full featured and user friendly input method user interface. It also may help developers to develop input method easily.</p>

<p><b>00-upstream-settings</b> is a text configuration file of dconf and can be converted to /etc/dconf/db/ibus by <b>dconf update</b> command with a write privilege in /etc/dconf/db. /etc/dconf/db/ibus is a database file of dconf and saves the IBus default settings. The saved keys and values can be readed by dconf command.</p>

 <pre>env DCONF_PROFILE=ibus dconf list /desktop/ibus/</pre>  <h2>BUGS</h2>
<p>If you find a bug, please report it at https://github.com/ibus/ibus/issues</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dconf/">dconf</a></b>(1) <b><a href="/docs/linux/man/5-ibus/">ibus</a></b>(5)</p>
