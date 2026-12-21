---
title: "systemd-logind(8)"
name: "systemd-logind"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-logind/"
description: "systemd-logind.service, systemd-logind – Login manager"
---

<p>systemd-logind.service, systemd-logind – Login manager</p> <h2>SYNOPSIS</h2>
<p>systemd-logind.service</p><p>/usr/lib/systemd/systemd-logind</p><h2>DESCRIPTION</h2>
<p><b>systemd-logind</b> is a system service that manages user logins. It is responsible for:</p>

<p>•Keeping track of users and sessions, their processes and their idle state. This is implemented by allocating a systemd slice unit for each user below user.slice, and a scope unit below it for each concurrent session of a user. Also, a per-user service manager is started as system service instance of user@.service for each logged in user.</p>

<p>•Generating and managing session IDs. If auditing is available and an audit session ID is already set for a session, then this ID is reused as the session ID. Otherwise, an independent session counter is used.</p>

<p>•Providing <b>polkit</b>[1]-based access for users for operations such as system shutdown or sleep</p>

<p>•Implementing a shutdown/sleep inhibition logic for applications</p>

<p>•Handling of power/sleep hardware keys</p>

<p>•Multi-seat management</p>

<p>•Session switch management</p>

<p>•Device access management for users</p>

<p>•Automatic spawning of text logins (gettys) on virtual console activation and user runtime directory management</p>

<p>•Scheduled shutdown</p>

<p>•Sending &quot;wall&quot; messages</p>
<p>User sessions are registered with logind via the <b><a href="/docs/linux/man/8-pam_systemd/">pam_systemd</a></b>(8) PAM module.</p>
<p>See <b>logind.conf</b>(5) for information about the configuration of this service.</p>
<p>See <b><a href="/docs/linux/man/3-sd-login/">sd-login</a></b>(3) for information about the basic concepts of logind such as users, sessions and seats.</p>
<p>See <b>org.freedesktop.login1</b>(5) and <b>org.freedesktop.LogControl1</b>(5) for information about the D-Bus APIs systemd-logind provides.</p>
<p>In addition to the D-Bus interface, systemd-logind also provides a Varlink interface <b>io.systemd.Shutdown</b> for shutting down or rebooting the system. It supports <b>PowerOff</b>, <b>Reboot</b>, <b>Halt</b>, <b>KExec</b>, and <b>SoftReboot</b> methods. Each method accepts an optional <i>skipInhibitors</i> boolean parameter to bypass active block inhibitors (matching the <b>SD_LOGIND_SKIP_INHIBITORS</b> flag of the D-Bus interface). The interface can be queried with <b>varlinkctl introspect /run/systemd/io.systemd.Login io.systemd.Shutdown</b>.</p>
<p>For more information see <b>Inhibitor Locks</b>[2].</p>
<p>If you are interested in writing a display manager that makes use of logind, please have look at <b>Writing Display Managers</b>[3]. If you are interested in writing a desktop environment that makes use of logind, please have look at <b>Writing Desktop Environments</b>[4].</p> <h2>SIGNAL</h2>
<p><b>SIGHUP</b></p>
<p>Reloads the service configuration file.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd-user-sessions.service</b>(8), <b><a href="/docs/linux/man/1-loginctl/">loginctl</a></b>(1), <b>logind.conf</b>(5), <b><a href="/docs/linux/man/8-pam_systemd/">pam_systemd</a></b>(8), <b><a href="/docs/linux/man/3-sd-login/">sd-login</a></b>(3), <b>org.freedesktop.login1</b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>polkit</dd>
</dl>
<p>https://www.freedesktop.org/wiki/Software/polkit</p>
<dl> 
<dt> 2.</dt> 
<dd>Inhibitor Locks</dd>
</dl>
<p>https://systemd.io/INHIBITOR_LOCKS</p>
<dl> 
<dt> 3.</dt> 
<dd>Writing Display Managers</dd>
</dl>
<p>https://systemd.io/WRITING_DISPLAY_MANAGERS</p>
<dl> 
<dt> 4.</dt> 
<dd>Writing Desktop Environments</dd>
</dl>
<p>https://systemd.io/WRITING_DESKTOP_ENVIRONMENTS</p>
