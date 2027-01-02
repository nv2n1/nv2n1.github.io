---
title: "wmanagerrc-update(1)"
name: "wmanagerrc-update"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmanagerrc-update/"
description: "wmanagerrc-update – update your wmanager settings automatically"
---

<p><code>wmanagerrc-update</code> – update your wmanager settings automatically</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wmanagerrc-update</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>wmanagerrc-update</code> program creates or updates the ~/.wmanagerrc file with a list of X11 window managers currently installed on the system. On systems that do not have a convention for registering X window managers, <code>wmanagerrc-update</code> simply copies the contents of the ~/.wmanagerrc.user file to ~/.wmanagerrc.</p>
<p>On systems that register the installed X window managers, the <code>wmanagerrc-update</code> program adds all of them to the wmanager(1) configuration so that they are available soon after installation. Currently, only Debian GNU/Linux and similar systems that use the update-alternaties(8) mechanism are supported. Locally installed window managers and things not registered as alternatives for <a href="/docs/linux/man/1-x-window-manager/">x-window-manager</a>(1) can be added to the file ~/.wmanagerrc.user in the .wmanagerrc format; see the wmanager(1) README file, usually /usr/share/doc/wmanager/README.gz, for more information. The <code>wmanagerrc-update</code> program uses the entries first from ~/.wmanagerrc.user, then from the the registered window managers, in the order of update-alternatives(8) priorities. You can override this by listing entries in wanted order in ~/.wmanagerrc.order, separated by whitespace.</p> <h2>BUGS</h2>
<p>Concurrent <code>wmanagerrc-update</code> processes may clobber the .wmanagerrc file.</p> <h2>SEE ALSO</h2>
<p>wmanager(1), wmanager-loop(1), update-alternatives(8)</p> <h2>HISTORY</h2>
<p>The <code>wmanagerrc-update</code> program was written by Tommi Virtanen in 2000 and later modified by Peter Pentchev. This manual page was originally written in perldoc format by Tommi Virtanen in 2000, and converted to mdoc format and updated by Peter Pentchev in 2008.</p> <h2>AUTHORS</h2>
<p>Tommi Virtanen ⟨tv@debian.org⟩ <br/> Peter Pentchev ⟨roam@ringlet.net⟩</p>
