---
title: "makepkg(8)"
name: "makepkg"
section: "8"
letter: "m"
url: "/docs/linux/man/8-makepkg/"
description: "makepkg – package build utility"
---

<p>makepkg – package build utility</p> <h2>SYNOPSIS</h2>
<pre><code>makepkg [options] [ENVVAR=value] [ENVVAR+=value] ...</code></pre><h2>DESCRIPTION</h2>
<p><i>makepkg</i> is a script to automate the building of packages. The requirements for using the script are a build-capable *nix platform and a custom build script for each package you wish to build (known as a PKGBUILD). See <b>PKGBUILD</b>(5) for details on creating your own build scripts.</p>
<p>The advantage to a script-based build is that the work is only done once. Once you have the build script for a package, <i>makepkg</i> will do the rest: download and validate source files, check dependencies, configure the build-time settings, build the package, install the package into a temporary root, make customizations, generate meta-info, and package the whole thing up for pacman to use.</p>

<p><br/>
<b>Note</b></p><p><i>makepkg</i> uses your current locale by default and does not unset it when building packages. If you wish to share your build output with others when seeking help or for other purposes, you may wish to run &quot;LC_ALL=C makepkg&quot; so your logs and output are not localized.</p>
 <h2>OPTIONS</h2>
<p><b>-A, --ignorearch</b></p>
<p>Ignore a missing or incomplete arch field in the build script. This is for rebuilding packages from source when the PKGBUILD may be slightly outdated and not updated with an arch=('yourarch') field.</p>
<p><b>-c, --clean</b></p>
<p>Clean up leftover work files and directories after a successful build.</p>
<p><b>--config</b> &lt;file&gt;</p>
<p>Use an alternate configuration file instead of the /etc/makepkg.conf default.</p>
<p><b>-d, --nodeps</b></p>
<p>Do not perform any dependency checks. This will let you override and ignore any dependencies required. There is a good chance this option will break the build process if all of the dependencies are not installed.</p>
<p><b>-e, --noextract</b></p>
<p>Do not extract source files or run the prepare() function (if present); use whatever source already exists in the $srcdir/ directory. This is handy if you want to go into $srcdir/ and manually patch or tweak code, then make a package out of the result. Keep in mind that creating a patch may be a better solution to allow others to use your PKGBUILD.</p>
<p><b>--verifysource</b></p>
<p>For each source file in the source array of PKGBUILD, download the file if required and perform the integrity checks. No extraction or build is performed. Dependencies specified in the PKGBUILD will not be handled unless --syncdeps is used. Useful for performing subsequent offline builds.</p>
<p><b>-f, --force</b></p>
<p>makepkg will not build a package if a built package already exists in the PKGDEST (set in <b>makepkg.conf</b>(5)) directory, which may default to the current directory. This allows the built package to be overwritten.</p>
<p><b>-g, --geninteg</b></p>
<p>For each source file in the source array of PKGBUILD, download the file if required and generate integrity checks. The integrity checks generated are determined by the checks present in the PKGBUILD, falling back to the value of the INTEGRITY_CHECK array in makepkg.conf(5) if these are absent. This output can be redirected into your PKGBUILD for source validation using &quot;makepkg -g &gt;&gt; PKGBUILD&quot;.</p>
<p><b>--skipinteg</b></p>
<p>Do not perform any integrity checks (checksum and PGP) on source files.</p>
<p><b>--skipchecksums</b></p>
<p>Do not verify checksums of source files.</p>
<p><b>--skippgpcheck</b></p>
<p>Do not verify PGP signatures of source files.</p>
<p><b>-h, --help</b></p>
<p>Output syntax and command line options.</p>
<p><b>--holdver</b></p>
<p>When using VCS sources (<b>PKGBUILD</b>(5)) any currently checked out source will not be updated to the latest revision.</p>
<p><b>-i, --install</b></p>
<p>Install or upgrade the package after a successful build using <b>pacman</b>(8).</p>
<p><b>-L, --log</b></p>
<p>Enable logging. This will use the <b>tee</b> program to send the output of each of the PKGBUILD functions to both the console and to a text file in the build directory named pkgbase-pkgver-pkgrel-arch-&lt;function&gt;.log. As mentioned above, the logs will be localized so you may want to set your locale accordingly if sharing the log output with others.</p>
<p><b>-m, --nocolor</b></p>
<p>Disable color in output messages.</p>
<p><b>-o, --nobuild</b></p>
<p>Download and extract files, run the prepare() function, but do not build them. Useful with the <i>--noextract</i> option if you wish to tweak the files in $srcdir/ before building.</p>
<p><b>-p</b> &lt;buildscript&gt;</p>
<p>Read the package script buildscript instead of the PKGBUILD default; see <b>PKGBUILD</b>(5). The buildscript must be located in the directory makepkg is called from.</p>
<p><b>-r, --rmdeps</b></p>
<p>Upon successful build, remove any dependencies installed by makepkg during dependency auto-resolution and installation when using -s.</p>
<p><b>-R, --repackage</b></p>
<p>Repackage contents of the package without rebuilding the package. This is useful if you forgot, for example, a dependency or install file in your PKGBUILD and the build itself will not change.</p>
<p><b>-s, --syncdeps</b></p>
<p>Install missing dependencies using pacman. When build-time or run-time dependencies are not found, pacman will try to resolve them. If successful, the missing packages will be downloaded and installed.</p>
<p><b>-S, --source</b></p>
<p>Do not actually build the package, but build a source-only tarball that does not include sources that can be fetched via a download URL. This is useful for passing a single tarball to another program such as a chroot, remote builder, or a tarball upload. Because integrity checks are verified, all source files of the package need to be present or downloadable.</p>
<p><b>-V, --version</b></p>
<p>Display version information.</p>
<p><b>-C, --cleanbuild</b></p>
<p>Clean build artifacts from previous runs of makepkg in the current directory by removing $srcdir before building the package.</p>
<p><b>-D</b> &lt;dir&gt;, <b>--dir</b> &lt;dir&gt;</p>
<p>Change to directory &lt;dir&gt; before reading the PKGBUILD or doing anything else.</p>
<p><b>--allsource</b></p>
<p>Do not actually build the package, but build a source-only tarball that includes all sources, including those that are normally downloaded via makepkg. This is useful for passing a single tarball to another program such as a chroot or remote builder. It will also satisfy requirements of the GPL when distributing binary packages.</p>
<p><b>--check</b></p>
<p>Run the check() function in the PKGBUILD, overriding the setting in <b>makepkg.conf</b>(5).</p>
<p><b>--noarchive</b></p>
<p>Do not create the archive at the end of the build process. This can be useful to test the package() function or if your target distribution does not use pacman.</p>
<p><b>--nocheck</b></p>
<p>Do not run the check() function in the PKGBUILD or handle the checkdepends.</p>
<p><b>--noprepare</b></p>
<p>Do not run the prepare() function in the PKGBUILD.</p>
<p><b>--noverify</b></p>
<p>Do not run the verify() function in the PKGBUILD.</p>
<p><b>--sign</b></p>
<p>Sign the resulting package with gpg, overriding the setting in <b>makepkg.conf</b>(5).</p>
<p><b>--nosign</b></p>
<p>Do not create a signature for the built package.</p>
<p><b>--key</b> &lt;key&gt;</p>
<p>Specify a key to use when signing packages, overriding the GPGKEY setting in <b>makepkg.conf</b>(5). If not specified in either location, the default key from the keyring will be used.</p>
<p><b>--noconfirm</b></p>
<p>(Passed to pacman) Prevent pacman from waiting for user input before proceeding with operations.</p>
<p><b>--needed</b></p>
<p>(Passed to pacman) Tell pacman not to reinstall a target if it is already up-to-date. (used with <i>-i</i> / <i>--install</i>).</p>
<p><b>--asdeps</b></p>
<p>(Passed to pacman) Install packages as non-explicitly installed (used with <i>-i</i> / <i>--install</i>).</p>
<p><b>--noprogressbar</b></p>
<p>(Passed to pacman) Prevent pacman from displaying a progress bar; useful if you are redirecting makepkg output to file.</p>
<p><b>--packagelist</b></p>
<p>List the package filenames that would be produced without building. Listed package filenames include PKGDEST and PKGEXT.</p>
<p><b>--printsrcinfo</b></p>
<p>Generate and print the SRCINFO file to stdout.</p> <h2>ADDITIONAL FEATURES</h2>
<p>makepkg supports building development versions of packages without having to manually update the pkgver in the PKGBUILD. This was formerly done using the separate utility <i>versionpkg</i>. See <b>PKGBUILD</b>(5) for details on how to set up a development PKGBUILD.</p> <h2>REPRODUCIBILITY</h2>
<p>makepkg is designed to be compatible with Reproducible Builds. If the <b>SOURCE_DATE_EPOCH</b> environment variable is set, it will be exported to subprocesses, and source and package file modification times and package metadata will be unified based on the timestamp specified.</p>
<p>If the <b>SOURCE_DATE_EPOCH</b> environment variable is not set, makepkg will use its own start date for internal use, but will not unify source file timestamps before building.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>MAKEPKG_LIBRARY</b>=&quot;/path/to/directory&quot;</p>
<p>Use an alternative libmakepkg path instead of the /usr/share/makepkg default.</p>
<p><b>PACMAN</b></p>
<p>The command that will be used to check for missing dependencies and to install and remove packages. Pacman’s <i>-Qq</i>, <i>-Rns</i>, <i>-S</i>, <i>-T</i>, and <i>-U</i> operations must be supported by this command. If the variable is not set or empty, makepkg will fall back to ‘pacman’.</p>
<p><b>MAKEPKG_CONF=</b>&quot;/path/to/file&quot;</p>
<p>Use an alternate config file instead of the /etc/makepkg.conf default.</p>
<p><b>MAKEPKG_GIT_CONFIG=</b>&quot;/path/to/file&quot;</p>
<p>Use an alternate config file for Git instead of the /etc/makepkg.d/gitconfig default. makepkg always prevents Git from loading any other config files.</p>
<p><b>PKGDEST=</b>&quot;/path/to/directory&quot;</p>
<p>Directory where the resulting packages will be stored. Overrides the corresponding value defined in <b>makepkg.conf</b>(5).</p>
<p><b>SRCDEST=</b>&quot;/path/to/directory&quot;</p>
<p>Directory where the downloaded sources will be stored. Overrides the corresponding value defined in <b>makepkg.conf</b>(5).</p>
<p><b>SRCPKGDEST=</b>&quot;/path/to/directory&quot;</p>
<p>Directory where source package files will be stored. Overrides the corresponding value defined in <b>makepkg.conf</b>(5).</p>
<p><b>LOGDEST=</b>&quot;/path/to/directory&quot;</p>
<p>Directory where generated log files will be stored. Overrides the corresponding value defined in <b>makepkg.conf</b>(5).</p>
<p><b>PACKAGER=</b>&quot;John Doe &lt;john@doe.com&gt;&quot;</p>
<p>String to identify the creator of the resulting package. Overrides the corresponding value defined in <b>makepkg.conf</b>(5).</p>
<p><b>BUILDDIR=</b>&quot;/path/to/directory&quot;</p>
<p>Directory where the package will be built. Overrides the corresponding value defined in <b>makepkg.conf</b>(5).</p>
<p><b>CARCH=</b>&quot;(i686|x86_64)&quot;</p>
<p>Force build for a specific architecture. Useful for cross-compiling. Overrides the corresponding value defined in <b>makepkg.conf</b>(5).</p>
<p><b>PKGEXT=</b>&quot;.pkg.tar.gz&quot;, <b>SRCEXT=</b>&quot;.src.tar.gz&quot;</p>
<p>Sets the compression used when making compiled or source packages. Overrides the corresponding value defined in <b>makepkg.conf</b>(5).</p>
<p><b>GNUPGHOME=</b>&quot;/path/to/directory&quot;</p>
<p>Directory where the gpg keyring for signing the built package is stored.</p>
<p><b>GPGKEY=</b>&quot;keyid&quot;</p>
<p>Specify a key to use when signing packages, overriding the GPGKEY setting in <b>makepkg.conf</b>(5).</p>
<p><b>SOURCE_DATE_EPOCH=</b>&quot;&lt;date&gt;&quot;</p>
<p>Used for Reproducible Builds.</p>
<p><b>BUILDTOOL=</b>&quot;&lt;name&gt;&quot;</p>
<p>The name of a tool ecosystem used to set up the build environment. Used for defining a spec for reproducible builds, e.g. the <b>makepkg.conf</b>(5) used.</p>
<p><b>BUILDTOOLVER=</b>&quot;&lt;version&gt;&quot;</p>
<p>The version of the <i>$BUILDTOOL</i> used.</p>
<p><b>MAKEPKG_LINT_PKGBUILD=</b>0</p>
<p>Setting to 0 disables PKGBUILD linting within makepkg. Useful on systems with slow bash subshell operations, or on PKGBUILDs with extreme amounts of package splitting.</p> <h2>CONFIGURATION</h2>
<p>See <b>makepkg.conf</b>(5) for more details on configuring makepkg using the <i>makepkg.conf</i> file.</p> <h2>ERRORS</h2>
<p>On exit, makepkg will return one of the following error codes.</p>
<p>0</p>
<p>Normal exit condition.</p>
<p>1</p>
<p>Unknown cause of failure.</p>
<p>2</p>
<p>Error in configuration file.</p>
<p>3</p>
<p>User specified an invalid option.</p>
<p>4</p>
<p>Error in user-supplied function in PKGBUILD.</p>
<p>5</p>
<p>Failed to create a viable package.</p>
<p>6</p>
<p>A source or auxiliary file specified in the PKGBUILD is missing.</p>
<p>7</p>
<p>The PKGDIR is missing.</p>
<p>8</p>
<p>Failed to install dependencies.</p>
<p>9</p>
<p>Failed to remove dependencies.</p>
<p>10</p>
<p>User attempted to run makepkg as root.</p>
<p>11</p>
<p>User lacks permissions to build or install to a given location.</p>
<p>12</p>
<p>Error parsing PKGBUILD.</p>
<p>13</p>
<p>A package has already been built.</p>
<p>14</p>
<p>The package failed to install.</p>
<p>15</p>
<p>Programs necessary to run makepkg are missing.</p>
<p>16</p>
<p>Specified GPG key does not exist or failed to sign package.</p>
<p>17</p>
<p>The local repository is not a clone of the source repository specified in PKGBUILD.</p> <h2>SEE ALSO</h2>
<p><b>makepkg.conf</b>(5), <b>PKGBUILD</b>(5), <b>pacman</b>(8)</p>
<p>See the pacman website at https://archlinux.org/pacman/ for current information on pacman and its related tools.</p> <h2>BUGS</h2>
<p>Bugs? You must be kidding; there are no bugs in this software. But if we happen to be wrong, please report them to the issue tracker at https://gitlab.archlinux.org/pacman/pacman/-/issues with specific information such as your command-line, the nature of the bug, and even the package database if it helps.</p> <h2>AUTHORS</h2>
<p>Current maintainers:</p>

<p>•Allan McRae &lt;allan@archlinux.org&gt;</p>

<p>•Andrew Gregory &lt;andrew.gregory.8@gmail.com&gt;</p>

<p>•Morgan Adamiec &lt;morganamilo@archlinux.org&gt;</p>
<p>Past major contributors:</p>

<p>•Judd Vinet &lt;jvinet@zeroflux.org&gt;</p>

<p>•Aurelien Foret &lt;aurelien@archlinux.org&gt;</p>

<p>•Aaron Griffin &lt;aaron@archlinux.org&gt;</p>

<p>•Dan McGee &lt;dan@archlinux.org&gt;</p>

<p>•Xavier Chantry &lt;shiningxc@gmail.com&gt;</p>

<p>•Nagy Gabor &lt;ngaba@bibl.u-szeged.hu&gt;</p>

<p>•Dave Reisner &lt;dreisner@archlinux.org&gt;</p>

<p>•Eli Schwartz &lt;eschwartz@archlinux.org&gt;</p>
<p>For additional contributors, use git shortlog -s on the pacman.git repository.</p>
