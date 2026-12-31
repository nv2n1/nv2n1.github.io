---

title: "flatpak-spawn(1)"
name: "flatpak-spawn"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-spawn/"
description: "flatpak-spawn – Run commands in a sandbox"
---

<p>flatpak-spawn – Run commands in a sandbox</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak-spawn [OPTION...] COMMAND [ARGUMENT...]</code></pre><h2>DESCRIPTION</h2>
<p>Unlike other flatpak commands, <b>flatpak-spawn</b> is available to applications inside the sandbox. It runs COMMAND outside the sandbox: either in another sandbox, or on the host.</p>
<p>When called without <b>--host</b>, <b>flatpak-spawn</b> uses the Flatpak portal to create a copy of the sandbox it was called from, optionally using tighter permissions and optionally the latest version of the app and runtime (see <b>--latest-version</b>).</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information</p>
<p><b>--forward-fd=FD</b></p>
<p>Forward a file descriptor</p>
<p><b>--clear-env</b></p>
<p>Run with a clean environment</p>
<p><b>--watch-bus</b></p>
<p>Make the spawned command exit when <b>flatpak-spawn</b> itself exits; notably, this occurs when its connection to the session bus is closed.</p>
<p><b>--env=VAR=VALUE</b></p>
<p>Set an environment variable</p>
<p><b>--latest-version</b></p>
<p>Use the latest version of the refs that are used to set up the sandbox</p>
<p><b>--no-network</b></p>
<p>Run without network access</p>
<p><b>--sandbox</b></p>
<p>Run fully sandboxed. See the documentation for the <b>--sandbox</b> option in <b><a href="/docs/linux/man/1-flatpak-run/">flatpak-run</a></b>(1)</p><p>See the <b>--sandbox-expose</b> and <b>--sandbox-expose-ro</b> options for selective file access.</p> <p><b>--sandbox-expose=NAME</b></p>
<p>Expose read-write access to a file in the sandbox.</p><p>Note that absolute paths or subdirectories are not allowed. The files must be in the sandbox subdirectory of the instance directory (i.e. ~/.var/app/$APP_ID/sandbox).</p>
<p>This option is useful in combination with <b>--sandbox</b> (otherwise the instance directory is accessible anyway).</p> <p><b>--sandbox-expose-ro=NAME</b></p>
<p>Expose readonly access to a file in the sandbox.</p><p>Note that absolute paths or subdirectories are not allowed. The files must be in the sandbox subdirectory of the instance directory (i.e. ~/.var/app/$APP_ID/sandbox).</p>
<p>This option is useful in combination with <b>--sandbox</b> (otherwise the instance directory is accessible anyway).</p> <p><b>--host</b></p>
<p>Run the command unsandboxed on the host. This requires access to the org.freedesktop.Flatpak D-Bus interface.</p>
<p><b>--directory=DIR</b></p>
<p>The working directory in which to run the command.</p><p>Note that the given directory must exist in the sandbox or, when used in conjunction with <b>--host</b>, on the host.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak-spawn ls /var/run</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1)</p>
