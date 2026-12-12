---

title: "flatpak-spawn(1)"
name: "flatpak-spawn"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-spawn/"
description: "flatpak-spawn – Run commands in a sandbox"
---

<p> flatpak-spawn &#8211; Run commands in a sandbox </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>flatpak-spawn</code> [OPTION&#8230;] COMMAND [ARGUMENT&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>Unlike other flatpak commands, <code>flatpak-spawn</code> is available to applications inside the sandbox. It runs COMMAND outside the sandbox, either in another sandbox, or on the host. </dd>
<p> <code>flatpak-spawn</code> uses the Flatpak portal to create a copy the sandbox it was called from, optionally using tighter permissions and the latest version of the app and runtime.</p>
<h2>OPTIONS</h2>
<p> The following options are understood: </p>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Show help options and exit.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Print debug information</dd></dl>
<p> <code>--forward-fd=FD</code></p>
<dl>
<dd> Forward a file descriptor</dd></dl>
<p> <code>--clear-env</code></p>
<dl>
<dd> Run with a clean environment</dd></dl>
<p> <code>--watch-bus</code></p>
<dl>
<dd> Make the spawned command exit if we do</dd></dl>
<p> <code>--env=VAR=VALUE</code></p>
<dl>
<dd> Set an environment variable</dd></dl>
<p> <code>--latest-version</code></p>
<dl>
<dd> Use the latest version of the refs that are used to set up the sandbox</dd></dl>
<p> <code>--no-network</code></p>
<dl>
<dd> Run without network access</dd></dl>
<p> <code>--sandbox</code></p>
<dl>
<dd> Run fully sandboxed. </dd>
<p> See the <code>--sandbox-expose</code> and <code>--sandbox-expose-ro</code> options for selective file access.</dl>
<p> <code>--sandbox-expose=NAME</code></p>
<dl>
<dd> Expose read-write access to a file in the sandbox. </dd>
<p> Note that absolute paths or subdirectories are not allowed. The files must be in the sandbox subdirectory of the instance directory (i.e. ~/.var/app/$APP_ID/sandbox). </p>
<p> This option is useful in combination with <code>--sandbox</code> (otherwise the instance directory is accessible anyway).</dl>
<p> <code>--sandbox-expose-ro=NAME</code></p>
<dl>
<dd> Expose readonly access to a file in the sandbox. </dd>
<p> Note that absolute paths or subdirectories are not allowed. The files must be in the sandbox subdirectory of the instance directory (i.e. ~/.var/app/$APP_ID/sandbox). </p>
<p> This option is useful in combination with <code>--sandbox</code> (otherwise the instance directory is accessible anyway).</dl>
<p> <code>--host</code></p>
<dl>
<dd> Run the command unsandboxed on the host. This requires access to the org.freedesktop.Flatpak D-Bus interface</dd></dl>
<p> <code>--directory=DIR</code></p>
<dl>
<dd> The working directory in which to run the command. </dd>
<p> Note that the given directory must exist in the sandbox or, when used in conjunction with <code>--host</code>, on the host.</dl>
<h2>EXAMPLES</h2>
<p> <code>$ flatpak-spawn ls /var/run</code></p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-flatpak/">flatpak</a></code>(1) </p>
