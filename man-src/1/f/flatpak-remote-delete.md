---

title: "flatpak-remote-delete(1)"
name: "flatpak-remote-delete"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-delete/"
description: "flatpak-remote-delete – Delete a remote repository"
---

<p> flatpak-remote-delete &#8211; Delete a remote repository </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak remote-delete</code> [OPTION&#8230;] NAME</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Removes a remote repository from the flatpak repository configuration. NAME is the name of an existing remote. </dd>
<p> Unless overridden with the <code>--system</code>, <code>--user</code>, or <code>--installation</code> options, this command uses either the default system-wide installation or the per-user one, depending on which has the specified REMOTE.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>--user</code></p>
<dl>
<dd> Modify the per-user configuration.</dd></dl>
<p> <code>--system</code></p>
<dl>
<dd> Modify the default system-wide configuration.</dd></dl>
<p> <code>--installation=NAME</code></p>
<dl>
<dd> Modify a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <code>--installation=default</code> is equivalent to using <code>--system</code>.</dd></dl>
<p> <code>--force</code></p>
<dl>
<dd> Remove remote even if its in use by installed apps or runtimes.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information during command processing.</dd></dl>
<p> <code>--ostree-verbose</code></p>
<dl>
<dd> Print OSTree debug information during command processing.</dd></dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak --user remote-delete dried-raisins</code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remote-add/">flatpak-remote-add</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remote-modify/">flatpak-remote-modify</a></code>(1), <code><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></code>(1) </p>
