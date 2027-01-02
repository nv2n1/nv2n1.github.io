---
title: "debspawn(1)"
name: "debspawn"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debspawn/"
description: "debspawn – Build in nspawn containers"
---

<p>debspawn – Build in nspawn containers</p> <h2>SYNOPSIS</h2>
<pre><code>debspawn [-h|--help] [-c|--config] [--verbose] [--no-unicode] [--version] [--owner] [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the <b>debspawn</b> command.</p>
<p><b>debspawn</b> is a tool to build Debian packages in an isolated environment, using nspawn containers. By using containers, Debspawn can isolate builds from the host system much better than a regular chroot could. It also allows for more advanced features to manage builds, for example setting resource limits for individual builds.</p>
<p>Please keep in mind that Debspawn is not a security feature! While it provides a lot of isolation from the host system, you should not run arbitrary untrusted code with it. The usual warnings for all technology based on Linux containers apply here. See <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a>(1)</b> for more information on the container solution Debspawn uses.</p>
<p>Debspawn also allows one to run arbitrary custom commands in its environment. This is useful to execute a variety of non-package build and QA actions that make sense to be run in the same environment in which packages are usually built.</p>
<p>For more information about the Debspawn project, you can visit its <b>project page</b>[1].</p> <h2>SUBCOMMANDS</h2>
<p><b>debspawn</b> actions are invoked via subcommands. Refer to their individual manual pages for further details.</p>
<p><b>create</b></p>
<p>Create a new container base image for a specific suite, architecture and variant. A custom mirror location can also be provided. For details, see <b>debspawn-create(1)</b>.</p>
<p><b>list</b></p>
<p>List information about all container image that Debspawn knows on the current host. For details, see <b>debspawn-list(1)</b>.</p>
<p><b>exists</b></p>
<p>Check whether a specific container image exists.</p>
<p><b>delete</b></p>
<p>Delete a container base image and all data associated with it. For details, see <b>debspawn-delete(1)</b>.</p>
<p><b>update</b></p>
<p>Update a container base image, ensuring all packages are up to date and the image is set up properly for use with <b>debspawn</b>. For details, see <b>debspawn-update(1)</b>.</p>
<p><b>build</b></p>
<p>Build a Debian package in an isolated environment. For details, see <b>debspawn-build(1)</b>.</p>
<p><b>login</b></p>
<p>Get an interactive shell session in a container. For details, see <b>debspawn-login(1)</b>.</p>
<p><b>run</b></p>
<p>Run arbitrary commands in debspawn container session. This is primarily useful for using <b>debspawn</b> to isolate non-package build processes. For details, see <b>debspawn-run(1)</b>.</p> <h2>FLAGS</h2>
<p>-h|--help</p>
<p>Print brief help information about available commands.</p>
<p>-c|--config</p>
<p>Path to the global config file.</p>
<p>--verbose</p>
<p>Enable debug messages.</p>
<p>--no-unicode</p>
<p>Disable unicode support.</p>
<p>--version</p>
<p>Display the version of debspawn itself.</p>
<p>--owner</p>
<p>Set the user name/uid and group/gid separated by a colon whose behalf we are acting.</p> <h2>CONFIGURATION</h2>
<p>Configuration is read from an optional TOML file, located at /etc/debspawn/global.toml or a location specified with <b>--config</b>. Specifying a config file on the command line will skip loading of the global, system-wide configuration.</p>
<p>The following keys are valid at the document root level, all are optional:</p>
<p><b>OSImagesDir</b></p>
<p>Location for stored container images.</p>
<p><b>ResultsDir</b></p>
<p>Default output directory for build artifacts on successful builds.</p>
<p><b>APTCacheDir</b></p>
<p>Location for debspawn's package cache.</p>
<p><b>InjectedPkgsDir</b></p>
<p>Package files placed in the root of this directory are available to all containers to satisfy build dependencies, while ones placed in subdirectories with the OS image name (e.g. sid-arm64) will only be available to the specified container.</p>
<p><b>TempDir</b></p>
<p>Temporary data location (Default: /var/tmp/debspawn/).</p>
<p><b>DefaultBootstrapVariant</b></p>
<p>Set a default variant used for bootstrapping with debootstrap that gets used if no variant is explicitly set when creating a new image. Set to none to make &quot;no variant&quot; the default. (Default: buildd)</p>
<p><b>SyscallFilter</b></p>
<p>Set the system call filter used by <b>debspawn</b> containers. This will take a list of system call names or set names as described in the &quot;System Call Filtering&quot; section of <a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a>(5).</p><p>It also recognizes the special string-only values compat and nspawn-default, where compat will allow enough system calls to permit many builds and tests that would run in a regular sbuild(1) chroot to work with <b>debspawn</b> as well. By setting nspawn-default, the more restrictive defaults of <a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a>(1) are applied. (Default: compat)</p> <p><b>AllowUnsafePermissions</b></p>
<p>Boolean option. If set to true, unsafe options can be used for building software via <b>debspawn run</b>, such as making the host's /dev and /proc filesystems available from within the container. See the <i>--allow</i> option of <b>debspawn run</b> for more details. (Default: false)</p>
<p><b>CachePackages</b></p>
<p>Boolean option. If set to false, <b>debspawn</b> will not manage its own local cache of APT packages, but will instead always try to download them. It is only recommended to change this option if you are already running a separate APT package repository mirror or a caching proxy such as apt-cacher-ng(8). (Default: true)</p>
<p><b>BootstrapTool</b></p>
<p>Set the bootstrap tool that should be used for bootstrapping new images. The tool should have an interface compatible with <a href="/docs/linux/man/8-debootstrap/">debootstrap</a>(8). This option allows one to use alternative tools like mmdebstrap(1) with <b>debspawn</b>. (Default: debootstrap)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a>(1), <a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a>(1), sbuild(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthias Klumpp &lt;mak@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2022 Matthias Klumpp</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>project page</dd>
</dl>
<p>https://github.com/lkorigin/debspawn</p>
