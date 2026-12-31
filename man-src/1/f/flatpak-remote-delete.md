---

title: "flatpak-remote-delete(1)"
name: "flatpak-remote-delete"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-remote-delete/"
description: "flatpak-remote-delete – Delete a remote repository"
---

<p>flatpak-remote-delete – Delete a remote repository</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak remote-delete [OPTION...] NAME</code></pre><h2>DESCRIPTION</h2>
<p>Removes a remote repository from the flatpak repository configuration. NAME is the name of an existing remote.</p>
<p>Unless overridden with the <b>--system</b>, <b>--user</b>, or <b>--installation</b> options, this command uses either the default system-wide installation or the per-user one, depending on which has the specified REMOTE.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Modify the per-user configuration.</p>
<p><b>--system</b></p>
<p>Modify the default system-wide configuration.</p>
<p><b>--installation=NAME</b></p>
<p>Modify a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--force</b></p>
<p>Remove remote even if its in use by installed apps or runtimes.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak --user remote-delete dried-raisins</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-add/">flatpak-remote-add</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remote-modify/">flatpak-remote-modify</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-remotes/">flatpak-remotes</a></b>(1)</p>
