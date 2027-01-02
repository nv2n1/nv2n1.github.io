---
title: "greetd(1)"
name: "greetd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-greetd/"
description: "greetd – A login manager daemon"
---

<p>greetd – A login manager daemon</p> <h2>SYNOPSIS</h2>
<pre><code>greetd [options]</code></pre><h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help message and quit.</p>
<p><b>-c, --config &lt;config&gt;</b></p>
<p>Specifies the configuration file to use.</p>
<p><b>--vt &lt;vt&gt;</b></p>
<p>The VT to use, overwriting the value from the configuration file. This can be useful when starting an instance per VT if greetd cannot deduce the intended VT from an associated controlling terminal.</p> <h2>DESCRIPTION</h2>
<p>greetd was created to fill the need for a simple login manager that makes no assumptions about the applications it starts, thus being equally suitable for starting console sessions, Wayland sessions, or something else entirely.</p>
<p>greetd does not itself interact with the user, but relies on an external greeter process like agreety(1) to handle that aspect.</p> <h2>OPERATION</h2>
<p>greetd operates on <b>sessions</b>. A greeter creates a session, attempts to authenticate a user in it, and finally, uses it start an arbitrary application.</p>
<p>There are two types of preconfigured sessions: The default session, also known as the <b>greeter</b>, and the optional initial session, serving the purpose of &quot;auto-login&quot;. The initial session, if configured, is started once when greetd launches. The default session is started on launch if an initial session is not configured, and started again whenever no session is running, such as when the user logs out.</p>
<p>An IPC socket is exposed to this greeter, as reported by <b>GREETD_SOCK</b>. The greeter can use this to create, authenticate and finally start a session. For more information about the IPC layer, see greetd-ipc(7).</p>
<p>Once the greeter has requested the start of a session and terminated itself, greetd will start the new session. Once this session terminates, the process starts over.</p>
<p>greetd makes no assumptions about any sessions, including the greeter. They can be text-based, running in the active console, or full-on graphical environments.</p> <h2>CONFIGURATION</h2>
<p>greetd looks for a configuration file in /etc/greetd/config.toml by default. This can be overriden with a command-line argument.</p>
<p>For information on the config file format, see greetd(5).</p> <h2>AUTHORS</h2>
<p>Maintained by Kenny Levinsen &lt;contact@kl.wtf&gt;. For more information about greetd development, see https://git.sr.ht/~kennylevinsen/greetd.</p> <h2>SEE ALSO</h2>
<p><b>greetd</b>(5) <b>greetd-ipc</b>(7)</p>
