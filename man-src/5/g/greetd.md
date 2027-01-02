---
title: "greetd(5)"
name: "greetd"
section: "5"
letter: "g"
url: "/docs/linux/man/5-greetd/"
description: "greetd – configuration file"
---

<p>greetd – configuration file</p> <h2>DESCRIPTION</h2>
<p>greetd uses a simple TOML configuration file to define its behavior.</p> <h2>CONFIGURATION</h2>
<p>The configuration is divided into <b>sections</b>. Sections are delimited like so:</p>
 <pre>[section_name]
config_key = value</pre> <p>Configuration keys can be integer literals, or quote-delimited strings. The configuration sections are described below.</p> <h3>terminal</h3>
<p>This section contains terminal configuration.</p>
<p><b>vt</b> = num|&quot;next&quot;|&quot;current&quot;</p>
<p>The VT to run on. Can be the number of a specific VT, &quot;next&quot; to select the next available VT, or &quot;current&quot; to stay wherever greetd was started. The specific VT is evaluated at startup, and does not change during the execution of greetd.</p><p>If using the current or a specific VT, you must ensure that there are no other users of that VT. If using systemd with autovt and getty, conflict avoidance can be handled in the service unit with &quot;Conflicts=getty@ttyN.service&quot;, where N is the VT number.</p>
<p>Use of a specific VT with appropriate conflict avoidance is recommended.</p> <p><b>switch</b> = true|false</p>
<p>Whether or not to switch to <b>vt</b>.</p><p>If set to false and <b>vt</b> is not currently active VT, greetd will wait for <b>vt</b> to become active, before doing anything including starting greeter.</p>
<p>If set to true, greetd will switch current VT to <b>vt</b>,</p>
<p>Default is true.</p> <h3>general</h3>
<p>This section contains general configuration that does not fit in other sections nor deserved its own section.</p>
<p><b>source_profile</b> = true|false</p>
<p>Whether or not to source ~/.profile and /etc/profile if present when running commands. Defaults to true.</p>
<p><b>runfile</b> = path-to-runfile</p>
<p>Location of greetd's runfile that is created during the first run to prevent the initial session from being run again on session termination or on greetd restart.</p><p>This file should be in a location that is cleared during a reboot.</p> <h3>default_session</h3>
<p>This section describes the default session, also referred to as the <b>greeter</b>.</p>
<p><b>command</b> = command-line</p>
<p>The command-line that greetd will run to start the default session, e.g. &quot;agreety -c sway&quot;. The default session is automatically started when no other session is running, such as when a user session terminates or when greetd is initially started with no initial session configured.</p><p>The command-line is run by <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), and as such accepts standard POSIX shell syntax.</p>
<p>See <b>greetd-ipc</b>(7) for information on how a greeter can create sessions.</p> <p><b>user</b> = user</p>
<p>The user to use for running the greeter. Defaults to &quot;greeter&quot;.</p> <h3>initial_session</h3>
<p>This optional section describes the initial session, commonly referred to as &quot;auto-login&quot;.</p>
<p>The initial session will only be executed during the first run of greetd since boot in order to ensure signing out works properly and to prevent security issues whenever greetd or the greeter exit. This is checked through the presence of the runfile.</p>
<p><b>command</b> = command-line</p>
<p>The command-line that greetd will run to start the initial session, e.g. &quot;sway&quot;. The initial session will be started exactly once when greetd is initially launched.</p><p>The command-line is run by <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), and as such accepts standard POSIX shell syntax.</p> <p><b>user</b> = user</p>
<p>The user to use for running the initial session.</p> <h2>EXAMPLES</h2> <h3>Regular setup with agreety and sway</h3> <pre>[terminal]
vt = 1
[default_session]
command = &quot;agreety -c sway&quot;</pre> <h3>Auto-login</h3> <pre>[terminal]
vt = 1
[default_session]
command = &quot;agreety -c sway&quot;
[initial_session]
command = &quot;sway&quot;
user = &quot;john&quot;</pre> <h2>AUTHORS</h2>
<p>Maintained by Kenny Levinsen &lt;contact@kl.wtf&gt;. For more information about greetd development, see https://git.sr.ht/~kennylevinsen/greetd.</p> <h2>SEE ALSO</h2>
<p><b>greetd</b>(1) <b>greetd-ipc</b>(7)</p>
