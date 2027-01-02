---
title: "debspawn-run(1)"
name: "debspawn-run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debspawn-run/"
description: "debspawn-run – Run arbitrary commands in debspawn container session"
---

<p>debspawn-run – Run arbitrary commands in debspawn container session</p> <h2>SYNOPSIS</h2>
<pre><code>debspawn run [-h|--help] [--variant] [-a|--arch] [--suite] [--artifacts-out] [--build-dir] [--bind-build-dir] [--cachekey] [--init-command] [-x|--external-command] [--header] [--allow] [--boot] [--persistent] [--run-as] {NAME} {COMMAND}</code></pre><h2>DESCRIPTION</h2>
<p>This subcommand allows you to run arbitrary commands in an ephemeral <b>debspawn</b> container, using the same environment that is normally used for building packages.</p>
<p><b>debspawn run</b> is explicitly designed to be used by other automation tools for custom applications, and usually you will want to use <b>debspawn build</b> instead to build Debian packages.</p> <h2>OPTIONS</h2>
<p>NAME</p>
<p>The name of the container image (usually a distribution suite name).</p>
<p>COMMAND</p>
<p>The command to run.</p>
<p>-h|--help</p>
<p>Print brief help information about available commands.</p>
<p>--variant</p>
<p>Set the variant of the selected image, that was used for bootstrapping.</p>
<p>-a|--arch</p>
<p>The architecture of the base image that should be selected.</p>
<p>--suite</p>
<p>Explicitly set a suite name (instead of having it derived from the container name).</p>
<p>--artifacts-out</p>
<p>Directory on the host where artifacts can be stored. Mounted to /srv/artifacts in the guest.</p>
<p>--build-dir</p>
<p>Select a host directory that gets copied to /srv/build.</p>
<p>--bind-build-dir</p>
<p>Bindmount build directory instead of copying it. Mounts read-only by default, but can mount as writable as well if 'rw' is passed as value.</p>
<p>--cachekey</p>
<p>If set, use the specified cache-ID to store an initialized container image for faster initialization times. This may mean that the command passed in `--init-command` is skipped if the cache already existed.</p>
<p>--init-command</p>
<p>The command or command script used to set up the container.</p>
<p>-x|--external-command</p>
<p>If set, the command script(s) will be copied from the host to the container and then executed.</p>
<p>--header</p>
<p>Name of the task that is run, will be printed as header.</p>
<p>--allow</p>
<p>List one or more additional permissions to grant the container. Takes a comma-separated list of capability names.</p>
<p>--boot</p>
<p>Boot container image (requires the image to contain an init system).</p>
<p>--persistent</p>
<p>Make changes done by the command or script persistent, writing them back into the container base image after the run completes.</p>
<p>--run-as</p>
<p>Run the command as root (`privileged`, default) or as the container's unprivileged `builder` user (`unprivileged`).</p> <h2>SEE ALSO</h2>
<p>debspawn-build(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthias Klumpp &lt;mak@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2022 Matthias Klumpp</p>
