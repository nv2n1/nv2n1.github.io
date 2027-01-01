---
title: "rpm-plugin-unshare(8)"
name: "rpm-plugin-unshare"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpm-plugin-unshare/"
description: "rpm-plugin-unshare – Unshare plugin for the RPM Package Manager"
---

<p>rpm-plugin-unshare – Unshare plugin for the RPM Package Manager</p> <h2>DESCRIPTION</h2>
<p>This plugin allows using various Linux-specific namespace-related technologies inside transactions, such as to harden and limit scriptlet access to resources.</p> <h2>CONFIGURATION</h2>
<p>This plugin implements the following configurables:</p>
<p>%__transaction_unshare_paths</p>

<p>A colon-separated list of paths to privately mount during scriptlet execution. Typical examples would be `/tmp` to protect against insecure temporary file usage inside scriptlets, and `/home` to prevent scriptlets from accessing user home directories. When path unsharing is enabled, any mounts made from scriptlets are also private to the scriptlet (and vice versa, mount changes on the host are not visible to the scriptlet).</p><p>Private mounts in chroot-operations is unimplemented.</p> <p>%__transaction_unshare_nonet</p>

<p>Non-zero value disables network access during scriptlet execution.</p>
<p>See <b>rpm-plugins</b>(8) on how to control plugins in general.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-monitor/">dbus-monitor</a></b>(1), <b>rpm-plugins</b>(8)</p>
