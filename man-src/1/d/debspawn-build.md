---
title: "debspawn-build(1)"
name: "debspawn-build"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debspawn-build/"
description: "debspawn-build – Build Debian packages in a container"
---

<p>debspawn-build – Build Debian packages in a container</p> <h2>SYNOPSIS</h2>
<pre><code>debspawn build [-h|--help] [--variant] [-a|--arch] [--suite] [--sign] [--only] [--include-orig] [--buildflags] [--results-dir] [--maintainer] [--clean-source] [--lintian] [--no-buildlog] [-i|--interact] [--allow-network] [-e|--setenv] {SUITE} [DIR|DSC_FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Build a Debian package from a directory or source package *.dsc file. <b>debspawn</b> will create a new container for the respective build using the base image specified, build the package and return build artifacts in the default output directory /var/lib/debspawn/results/ unless a different location was specified via the <b>--results-dir</b> flag.</p>
<p>Downloaded packages that are build dependencies are cached and will be reused on subsequent builds if possible.</p>
<p>You can inject packages into the build environment that are not available in the preconfigured APT repositories by placing them in /var/lib/debspawn/injected-pkgs/${container-name}, or in /var/lib/debspawn/injected-pkgs/ to make a package available in all environments. Internally, <b>debspawn</b> will build a transient package repository with the respective packages and add it as a package source for APT.</p>
<p>If you want to debug the package build process, you can pass the <b>--interact</b> flag to <b>debspawn</b>. This will open an interactive root shell in the build environment post-build, no matter whether the build failed or succeeded. After investigating the issue / building the package manually, the shell can be exited and the user is asked whether <b>debspawn</b> should copy back the changes made in the packages' debian/ directory to the host to make them permanent. Please keep in mind that while interactive mode is enabled, no build log can be created.</p>
<p>By default, network access is disabled during the untrusted package build step. You can explicitly opt into network access with <b>--allow-network</b> if your build workflow requires it.</p> <h2>EXAMPLES</h2>
<p>You can build a package from its source directory, or just by passing a plain .dsc file to <b>debspawn build</b>. If the result should be automatically signed, the <b>--sign</b> flag needs to be passed too:</p>
 <pre>			$ <b>cd</b> ~/packages/hello
			$ <b>debspawn build</b> sid --sign
			$ <b>debspawn build</b> --arch=i386 cosmic ./hello_2.10-1.dsc
		</pre> <p>You can also build packages using <b>git-buildpackage</b> and <b>debspawn</b>. In this case the <b>--lintian</b> flag is also used to perform a Lintian static analysis check in the container after build:</p>
 <pre>			$ <b>gbp buildpackage</b> --git-builder='debspawn b sid --lintian --sign'
		</pre> <p>To debug a build issue interactively, the <b>--interact</b> flag can be used:</p>
 <pre>			$ <b>debspawn build</b> sid --interact
		</pre> <h2>OPTIONS</h2>
<p>-h|--help</p>
<p>Print brief help information about available commands.</p>
<p>--variant</p>
<p>Set the variant of the selected image, that was used for bootstrapping.</p>
<p>-a|--arch</p>
<p>The architecture of the base image that should be selected.</p>
<p>--suite</p>
<p>Explicitly set a suite name (instead of having it derived from the container name).</p>
<p>--sign</p>
<p>Sign the resulting package.</p>
<p>--only</p>
<p>Select only a specific set of packages to be built. Choices are: <b>binary</b>: Build only binary packages, no source files are to be built and/or distributed. <b>arch</b>: Build only architecture-specific binary packages. <b>indep</b>: Build only architecture-independent (arch:all) binary packages. <b>source</b>: Do a source-only build, no binary packages are made.</p>
<p>--include-orig</p>
<p>Forces the inclusion of the original source.</p>
<p>--buildflags</p>
<p>Set flags passed through to dpkg-buildpackage as semicolon-separated list.</p>
<p>--results-dir</p>
<p>Override the configured results directory and return artifacts at a custom location.</p>
<p>--maintainer</p>
<p>Set the name and email address of the maintainer for this package and upload, rather than using the information from the source tree's control file or changelog.</p>
<p>--clean-source</p>
<p>Run the d/rules clean target outside of the container. This means the package build dependencies need to be installed on the host system when building from a source directory.</p>
<p>--lintian</p>
<p>Run the Lintian static analysis tool for Debian packages after the package is built.</p>
<p>--no-buildlog</p>
<p>Do not write a build log.</p>
<p>-i|--interact</p>
<p>Run an interactive shell in the build environment after build. This implies `--no-buildlog` and disables the log.</p>
<p>--allow-network</p>
<p>Allow network access during the package build step (disabled by default).</p>
<p>-e|--setenv</p>
<p>Set an environment variable for the build process. Takes a `key=value` pair any may be defined multiple times to set different environment variables.</p> <h2>DIFFERENCES TO SBUILD</h2>
<p>On Debian, <b>sbuild</b> is the primary tool used for package building, which uses different technology. So naturally, the question is whether the sbuild build environments and the <b>debspawn</b> build environments are be identical or at least compatible.</p>
<p>Due to the different technology used, there may be subtle differences between <b>sbuild</b> chroots and <b>debspawn</b> containers. The differences should not have any impact on package builds, and any such occurrence is highly likely a bug in the package's build process. If you think it is not, please file a bug against Debspawn. We try to be as close to sbuild's default environment as possible, but unfortunately can not make any guarantees.</p>
<p>One way the build environment of <b>debspawn</b> differs from Debian's default <b>sbuild</b> setup intentionally is in its consistent use of unicode. By default, <b>debspawn</b> will ensure that unicode is always available and enabled. If you do not want this behavior, you can pass the <b>--no-unicode</b> flag to <b>debspawn build</b> to disable unicode in the tool itself and in the build environment.</p> <h2>SEE ALSO</h2>
<p>debspawn-update(1), debspawn-create(1), <a href="/docs/linux/man/1-dpkg-buildpackage/">dpkg-buildpackage</a>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matthias Klumpp &lt;mak@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018-2022 Matthias Klumpp</p>
