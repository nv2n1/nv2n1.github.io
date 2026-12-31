---

title: "flatpak-enter(1)"
name: "flatpak-enter"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-enter/"
description: "flatpak-enter – Enter an application or runtime's sandbox"
---

<p>flatpak-enter – Enter an application or runtime's sandbox</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak enter [OPTION...] INSTANCE COMMAND [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p>Enter a running sandbox.</p>
<p>INSTANCE must be either the pid of a process running in a flatpak sandbox, or the ID of a running application, or the instance ID of a running sandbox. You can use <b>flatpak ps</b> to find the instance IDs of running flatpaks.</p>
<p>COMMAND is the command to run in the sandbox. Extra arguments are passed on to the command.</p>
<p>This creates a new process within the running sandbox, with the same environment. This is useful when you want to debug a problem with a running application.</p>
<p>This command works as a regular user if the system support unprivileged user namespace. If that is not available you need to run run it like: <b>sudo -E flatpak enter</b>.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak enter 15345 sh</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-run/">flatpak-run</a></b>(1) <b><a href="/docs/linux/man/1-flatpak-ps/">flatpak-ps</a></b>(1)</p>
