---
title: "turnstiled.conf(5)"
name: "turnstiled-conf"
section: "5"
letter: "t"
url: "/docs/linux/man/5-turnstiled-conf/"
description: "turnstiled.conf – the turnstiled(8) configuration file"
---

<p>turnstiled.conf – the <b>turnstiled</b>(8) configuration file</p> <h2>DESCRIPTION</h2>
<p>The file <i>turnstiled.conf</i> contains the daemon's configuration. It typically resides in <i>/etc/turnstile</i> (or your sysconfdir of choice).</p>
<p>While the daemon can run without any configuration file thanks to its built-in defaults, there are many options that the user may want to adjust to their liking.</p> <h2>SYNTAX</h2>
<p>The configuration file has a simple line-based syntax. Each option line consists of the option name and option value separated by the '=' symbol.</p>
<p>Comments start with the '#' symbol. All whitespace is ignored, including lines containing only whitespace, trailing whitespace, leading whitespace and whitespace inbetween names.</p>
<p>Only 1024 characters at most are read per line, including whitespace. If longer, the rest is simply ignored.</p> <h2>OPTIONS</h2>
<p>This is the list of possible options, with their type and default value, as well as additional description.</p>
<p>Boolean options accept only the values <i>yes</i> and <i>no</i>. Other options may accept more values.</p>
<p><b>debug</b> (boolean: <i>no</i>)</p>
<p>Whether to output debug information. This is verbose logging that is only useful when investigating issues.</p>
<p><b>backend</b> (string: <i>dinit</i>)</p>
<p>The service backend to use. The default is build-dependent and in this case is set to <i>suss</i>.</p><p>Can also be set to <i>none</i> to disable the service backend. In that case, nothing will be spawned, but the daemon will still perform login tracking and auxiliary tasks such as rundir management.</p> <p><b>debug_stderr</b> (boolean: <i>no</i>)</p>
<p>Whether to print debug messages also to stderr.</p>
<p><b>linger</b> (combo: <i>maybe</i>)</p>
<p>Whether to keep already started services running even after the last login of the user is gone. The default behavior is to stop them unless a file with the same name as the user exists in <i>/var/lib/turnstiled/linger</i>.</p><p>It is not necessary to log in and out when the linger directory is changed, as the current state is checked upon last logout.</p>
<p>Note that lingering is disabled when <i>manage_rundir</i> is set to no. That is because various user services may be relying on the rundir's existence, and it cannot be deleted until the user is gone. This is overridable with an environment variable (for those who worked around it on their own).</p>
<p>Valid values are <i>yes</i>, <i>no</i> and <i>maybe</i>.</p> <p><b>rundir_path</b> (string: <i>/run/user/%u</i>)</p>
<p>The value of <i>$XDG_RUNTIME_DIR</i> that is exported into the user service environment. Special values <i>%u</i> (user ID), <i>%g</i> (group ID) and <i>%%</i> (the character '%') are allowed and substituted in the string. Set to empty string if you want to prevent it from being exported altogether.</p><p>It must not end with a slash, be relative or be just the root filesystem.</p>
<p>If you are using elogind, you should not mess with this path, and doing so will result in subtly broken systems. You should in general not mess with this path.</p> <p><b>manage_rundir</b> (boolean: <i>no</i>)</p>
<p>Whether to manage the <i>$XDG_RUNTIME_DIR</i>. This may conflict with other rundir management methods, such as elogind, so when turning it on, make sure this is not the case.</p><p>It is a requirement for the linger functionality to work.</p>
<p>The default is dependent on the build.</p> <p><b>export_dbus_address</b> (boolean: <i>yes</i>)</p>
<p>Whether to export <i>$DBUS_SESSION_BUS_ADDRESS</i> into the environment. When enabled, this will be exported and set to 'unix:path=RUNDIR/bus' where RUNDIR is the expanded value of <i>rundir_path</i>. This works regardless of if rundir is managed.</p>
<p><b>login_timeout</b> (integer: <i>60</i>)</p>
<p>The timeout for the login (in seconds). If the user services that are a part of the initial startup process take longer than this, the service manager	instance is terminated and all connections to the session are closed.</p>
<p><b>root_session</b> (boolean: <i>no</i>)</p>
<p>Whether to run a user service manager for root logins. By default, the root login is tracked but service manager is not run for it. If you override that, the root user is treated like any other user and will have its own user services. This may result in various gotchas, such root having a session bus, and so on.</p>
