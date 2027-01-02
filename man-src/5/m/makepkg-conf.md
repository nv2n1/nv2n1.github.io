---
title: "makepkg.conf(5)"
name: "makepkg-conf"
section: "5"
letter: "m"
url: "/docs/linux/man/5-makepkg-conf/"
description: "makepkg.conf – makepkg configuration file"
---

<p>makepkg.conf – makepkg configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/makepkg.conf, $XDG_CONFIG_HOME/pacman/makepkg.conf, ~/.makepkg.conf</code></pre><h2>DESCRIPTION</h2>
<p>Configuration options for makepkg are stored in makepkg.conf. This file is sourced so you can include any special compiler flags you wish to use. This is helpful when building for different architectures or with different optimizations. However, only the variables described below are exported to the build environment.</p>

<p><br/>
<b>Note</b></p><p>This does not guarantee that all package Makefiles will use your exported variables. Some of them are non-standard.</p>
 <p>The system-wide configuration file is found in /etc/makepkg.conf. Specific additions (e.g. build flags for additional languages) can be placed in /etc/makepkg.conf.d/*.conf.</p>
<p>Individual options can be overridden (or added to) on a per-user basis in $XDG_CONFIG_HOME/pacman/makepkg.conf or ~/.makepkg.conf, with the former taking priority.</p>
<p>The default file is fairly well commented, so it may be easiest to simply follow directions given there for customization.</p> <h2>OPTIONS</h2>
<p><b>DLAGENTS=(</b>'protocol::/path/to/command [options]' ...<b>)</b></p>
<p>Sets the download agents used to fetch source files specified with a URL in the <b>PKGBUILD</b>(5) file. Options can be specified for each command as well, and any protocol can have a download agent. Any spaces in option arguments are required to be escaped to avoid being split. Several examples are provided in the default makepkg.conf.</p><p>If present, %u will be replaced with the download URL. Otherwise, the download URL will be placed on the end of the command. If present, %o will be replaced with the local file name, plus a “.part” extension, which allows makepkg to handle resuming file downloads.</p> <p><b>VCSCLIENTS=(</b>'protocol::package' ...<b>)</b></p>
<p>Sets the packages required to fetch version controlled source files. When required, makepkg will check that these packages are installed or are included in the depends or makedepends arrays in the PKGBUILD.</p>
<p><b>CARCH=</b>&quot;carch&quot;</p>
<p>Specifies your computer architecture; possible values include such things as “i686”, “x86_64”, “ppc”, etc. This should be automatically set on installation.</p>
<p><b>CHOST=</b>&quot;chost&quot;</p>
<p>A string such as “i686-pc-linux-gnu”; do not touch this unless you know what you are doing. This can be commented out by most users if desired.</p>
<p><b>NPROC=</b>&quot;&quot;</p>
<p>Sets the number of processors to use for parallel jobs in makepkg. Note: this does not affect parallelization of tasks during ``build()`` and related functions.</p>
<p><b>CPPFLAGS=</b>&quot;cppflags&quot;</p>
<p>Flags used for the C preprocessor; see CFLAGS for more information.</p>
<p><b>CFLAGS=</b>&quot;cflags&quot;</p>
<p>Flags used for the C compiler. This is a key part to the use of makepkg. Usually several options are specified, and the most common string resembles something like this: “-march=i686 -O2 -pipe”. Another useful option may be -mcpu in place of -march. Read <a href="/docs/linux/man/1-gcc/">gcc</a>(1) for more details on the wide variety of compiler flags available.</p>
<p><b>CXXFLAGS=</b>&quot;cxxflags&quot;</p>
<p>Flags used for the C++ compiler; see CFLAGS for more info.</p>
<p><b>LDFLAGS=</b>&quot;ldflags&quot;</p>
<p>Flags used for the linker. Several options may be specified with common usage resembling “-Wl,--hash-style=gnu”. Read <a href="/docs/linux/man/1-ld/">ld</a>(1) for more details on available linker flags.</p>
<p><b>LTOFLAGS=</b>&quot;ltoflags&quot;</p>
<p>Additional compiler and linker flags appended to CFLAGS, CXXFLAGS and LDFLAGS when building with link time optimization. If empty, “-flto” is used.</p>
<p><b>MAKEFLAGS=</b>&quot;makeflags&quot;</p>
<p>This is often used to set the number of jobs used; for example, -j2. Other flags that make accepts can also be passed.</p>
<p><b>DEBUG_CFLAGS=</b>&quot;debug_cflags&quot;</p>
<p>Additional compiler flags appended to CFLAGS for use in debugging. Usually this would include: “-g”. Read <a href="/docs/linux/man/1-gcc/">gcc</a>(1) for more details on the wide variety of compiler flags available.</p>
<p><b>DEBUG_CXXFLAGS=</b>&quot;debug_cxxflags&quot;</p>
<p>Debug flags used for the C++ compiler; see DEBUG_CFLAGS for more info.</p>
<p><b>BUILDENV=(</b>!distcc !color !ccache check !sign<b>)</b></p>
<p>This array contains options that affect the build environment; the defaults are shown here. All options should always be left in the array; to enable or disable an option, simply remove or add an “!” at the front of the option. If an option is specified multiple times, the final value takes precedence. Each option works as follows:</p><p><b>distcc</b></p>
<p>Use the distributed C/C++/ObjC compiler to spread compilation among multiple machines. If this is enabled, DISTCC_HOSTS must be specified as well.</p>
<p><b>color</b></p>
<p>Colorize output messages, making output easier to read.</p>
<p><b>ccache</b></p>
<p>Use ccache to cache compilation by default. This allows for faster compiles if you are continuously recompiling the same packages. It can be disabled for individual packages by placing !ccache in the PKGBUILD options array.</p>
<p><b>check</b></p>
<p>Run the check() function if present in the PKGBUILD. This can be enabled or disabled for individual packages through the use of makepkg’s <i>--check</i> and <i>--nocheck</i> options, respectively.</p>
<p><b>sign</b></p>
<p>Generate a PGP signature file using GnuPG. This will execute <i>gpg --detach-sign</i> on the built package to generate a detached signature file, using the GPG agent, if it is available. The signature file will be the entire file name of the package with a “.sig” extension.</p> <p><b>DISTCC_HOSTS=</b>&quot;host1 ...&quot;</p>
<p>If using DistCC, this is used to specify a space-delimited list of hosts running in the DistCC cluster. In addition, you will want to modify your MAKEFLAGS.</p>
<p><b>BUILDDIR=</b>&quot;/path/to/directory&quot;</p>
<p>If this value is not set, packages will, by default, be built in subdirectories of the directory that makepkg is called from. This option allows setting the build location to another directory. Incorrect use of $startdir in a PKGBUILD may cause building with this option to fail.</p>
<p><b>GPGKEY=</b>&quot;&quot;</p>
<p>Specify a key to use for GPG signing instead of the default key in the keyring. Can be overridden with makepkg’s <i>--key</i> option.</p>
<p><b>OPTIONS=(</b>!strip docs libtool staticlibs emptydirs ...<b>)</b></p>
<p>This array contains options that affect default packaging. They are equivalent to options that can be placed in the PKGBUILD; the defaults are shown here. All options should always be left in the array; to enable or disable an option, simply remove or add an “!” at the front of the option. If an option is specified multiple times, the final value takes precedence. Each option works as follows:</p><p><b>strip</b></p>
<p>Strip symbols from binaries and libraries. If you frequently use a debugger on programs or libraries, it may be helpful to disable this option.</p>
<p><b>docs</b></p>
<p>Save doc directories. If you wish to delete doc directories, specify !docs in the array. The directories affected are specified by the DOC_DIRS variable.</p>
<p><b>libtool</b></p>
<p>Leave libtool (.la) files in packages. Specify !libtool to remove them.</p>
<p><b>staticlibs</b></p>
<p>Leave static library (.a) files in packages. Specify !staticlibs to remove them, if they have a shared counterpart.</p>
<p><b>emptydirs</b></p>
<p>Leave empty directories in packages.</p>
<p><b>zipman</b></p>
<p>Compress manual (man and info) pages with gzip. The directories affected are specified by the MAN_DIRS variable.</p>
<p><b>purge</b></p>
<p>Remove files specified by the PURGE_TARGETS variable from the package.</p>
<p><b>debug</b></p>
<p>Add the user-specified debug flags as specified in DEBUG_CFLAGS and DEBUG_CXXFLAGS to their counterpart buildflags. Creates a separate package containing the debug symbols when used with ‘strip’.</p>
<p><b>lto</b></p>
<p>Enable building packages using link time optimization. Adds the flags specified in LTOFLAGS to CFLAGS, CXXFLAGS and LDFLAGS (or “-flto” if LTOFLAGS is empty).</p>
<p><b>autodeps</b></p>
<p>Enable the automatic addition of libraries to the depends and provides arrays. Search library directories are controlled by the LIB_DIRS variable defined below.</p> <p><b>INTEGRITY_CHECK=(</b>check1 ...<b>)</b></p>
<p>File integrity checks to use. Multiple checks may be specified; this affects both generation and checking. The current valid options are: ck, md5, sha1, sha224, sha256, sha384, sha512, and b2.</p>
<p><b>STRIP_BINARIES=</b>&quot;--strip-all&quot;</p>
<p>Options to be used when stripping binaries. See <b><a href="/docs/linux/man/1-strip/">strip</a></b>(1) for details.</p>
<p><b>STRIP_SHARED=</b>&quot;--strip-unneeded&quot;</p>
<p>Options to be used when stripping shared libraries or PIE executables. See <b><a href="/docs/linux/man/1-strip/">strip</a></b>(1) for details.</p>
<p><b>STRIP_STATIC=</b>&quot;--strip-debug&quot;</p>
<p>Options to be used when stripping static libraries. See <b><a href="/docs/linux/man/1-strip/">strip</a></b>(1) for details.</p>
<p><b>MAN_DIRS=(</b>usr{,/local}{,/share}/{man,info} ...<b>)</b></p>
<p>If zipman is specified in the OPTIONS array, this variable will instruct makepkg where to look to compress manual (man and info) pages. If you build packages that are located in opt/, you may need to add the directory to this array. <b>NOTE:</b> Do not add the leading slash to the directory name.</p>
<p><b>DOC_DIRS=(</b>usr/{,share/}{doc,gtk-doc} ...<b>)</b></p>
<p>If !docs is specified in the OPTIONS array, this variable will instruct makepkg where to look to remove docs. If you build packages that are located in opt/, you may need to add the directory to this array. <b>NOTE:</b> Do not add the leading slash to the directory name.</p>
<p><b>LIB_DIRS=(</b>lib:usr/lib ...<b>)</b></p>
<p>If autodeps is specified in the OPTIONS array, this variable will instruct makepkg where to look to find libraries to add to the provides array. The format is &quot;prefix:path&quot;, where provides will be added for libraries found in &quot;path&quot; with the specified prefix added.</p>
<p><b>PURGE_TARGETS=(</b>usr/{,share}/info/dir .podlist *.pod...<b>)</b></p>
<p>If purge is specified in the OPTIONS array, this variable will instruct makepkg which files to remove from the package. This is useful for index files that are added by multiple packages.</p>
<p><b>DBGSRCDIR=</b>&quot;/usr/src/debug&quot;</p>
<p>If strip and debug are specified in the OPTIONS array, this variable will instruct makepkg where to place source files for installed binaries. The binaries will be modified to link this directory for the debugger search path.</p>
<p><b>PKGDEST=</b>&quot;/path/to/directory&quot;</p>
<p>If this value is not set, packages will, by default, be placed in the current directory (location of the <b>PKGBUILD</b>(5)). Many people like to keep all their packages in one place so this option allows for this behavior. A common location is “/home/packages”.</p>
<p><b>SRCDEST=</b>&quot;/path/to/directory&quot;</p>
<p>If this value is not set, downloaded source files will only be stored in the current directory. Many people like to keep all source files in a central location for easy cleanup, so this path can be set here.</p>
<p><b>SRCPKGDEST=</b>&quot;/path/to/directory&quot;</p>
<p>If this value is not set, source package files will be stored in in the current directory. Many people like to keep all source package files in a central location for easy cleanup, so this path can be set here.</p>
<p><b>LOGDEST=</b>&quot;/path/to/directory&quot;</p>
<p>If this value is not set, log files are written to the current directory. This centralizes the log location, facilitating cleanup and compression.</p>
<p><b>PACKAGER=</b>&quot;John Doe &lt;john@example.com&gt;&quot;</p>
<p>This value is used when querying a package to see who was the builder. The given format is required for PGP key lookup through WKD. It is recommended to change this to your name and email address.</p>
<p><b>COMPRESSGZ=</b>&quot;(gzip -c -f -n)&quot;, <b>COMPRESSBZ2=</b>&quot;(bzip2 -c -f)&quot;, <b>COMPRESSXZ=</b>&quot;(xz -c -z -)&quot;, <b>COMPRESSZST=</b>&quot;(zstd -c -z -)&quot;, <b>COMPRESSLZO</b>&quot;(lzop -q)&quot;, <b>COMPRESSLRZ=</b>&quot;(lrzip -q)&quot;, <b>COMPRESSLZ4=</b>&quot;(lz4 -q)&quot;, <b>COMPRESSZ=</b>&quot;(compress -c -f)&quot;, <b>COMPRESSLZ=</b>&quot;(lzip -c -f)&quot;</p>
<p>Sets the command and options used when compressing compiled or source packages in the named format.</p>
<p><b>PKGEXT=</b>&quot;.pkg.tar.gz&quot;, <b>SRCEXT=</b>&quot;.src.tar.gz&quot;</p>
<p>Sets the compression used when making compiled or source packages. Valid suffixes are .pkg or .src (for PKGEXT and SRCEXT respectively) followed by one of .tar.gz, .tar.bz2, .tar.xz, .tar.zst, .tar.lzo, .tar.lrz, .tar.lz4, .tar.lz and .tar.Z, or simply .tar to disable compression entirely.</p>
<p><b>PACMAN_AUTH=()</b></p>
<p>Specify a command prefix for running pacman as root. If unset, makepkg will check for the presence of <a href="/docs/linux/man/8-sudo/">sudo</a>(8) and <a href="/docs/linux/man/1-su/">su</a>(1) in turn, and try the first one it finds.</p><p>If present, %c will be replaced with the shell-quoted form of the command to run. Otherwise, the command to run is appended to the auth command.</p> <h2>SEE ALSO</h2>
<p><b>makepkg</b>(8), <b>pacman</b>(8), <b>PKGBUILD</b>(5)</p>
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
