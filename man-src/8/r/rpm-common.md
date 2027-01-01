---
title: "rpm-common(8)"
name: "rpm-common"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpm-common/"
description: "rpm-common – Operations and options common to the main rpm(8) executables"
---

<p>rpm-common – Operations and options common to the main <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) executables</p> <h2>SYNOPSIS</h2>
<p>RPMCMD [options] {-?|--help}</p><p>RPMCMD [options] --showrc</p><p>RPMCMD [options] --version</p><h2>DESCRIPTION</h2>
<p>The following <i>RPMCMD</i> executables share common configuration and the options and operations documented in this manual:</p>
<ul> <li><b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8)</li> <li><b><a href="/docs/linux/man/8-rpmdb/">rpmdb</a></b>(8)</li> <li><b><a href="/docs/linux/man/8-rpmkeys/">rpmkeys</a></b>(8)</li> <li><b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-rpmsign/">rpmsign</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-rpmspec/">rpmspec</a></b>(1)</li>
</ul> <h2>OPERATIONS</h2>
<p><b>-?</b>, <b>--help</b></p>
<p>Print a longer usage message than normal.</p>
<p><b>--version</b></p>
<p>Print a single line containing the version number of <b>rpm</b> being used.</p>
<p><b>--showrc</b></p>
<p>Dump information about <b>rpm</b> configuration to standard output.</p> <h2>OPTIONS</h2>
<p><b>--color</b> &lt;<i>MODE</i>&gt;</p>
<p>Use terminal colors for highlighting error and debug message, where <i>MODE</i> is one of:</p><ul> <li><b>always</b></li> <li><b>auto</b> (use color output on terminals)</li> <li><b>never</b> (default)</li>
</ul> <p><b>--dbpath</b> <i>DIRECTORY</i></p>
<p>Use the database in <i>DIRECTORY</i> rather than the default path <i>/var/lib/rpm</i>.</p>
<p><b>-D</b> '<i>MACRO</i> <i>EXPR</i>', <b>--define</b>='<i>MACRO</i> <i>EXPR</i>'</p>
<p>Defines <i>MACRO</i> with value <i>EXPR</i>.</p>
<p><b>-E</b> '<i>EXPR</i>', <b>--eval</b>='<i>EXPR</i>'</p>
<p>Prints <b>rpm-macros</b>(7) expansion of <i>EXPR</i>.</p>
<p><b>--load</b> <i>FILE</i></p>
<p>Load an individual <b>rpm-macrofile</b>(5).</p>
<p><b>--macros</b> <i>FILELIST</i></p>
<p>Replace the list of macro files to be loaded with <i>FILELIST</i>. See <b>Macro Configuration</b> for details.</p>
<p><b>--nodigest</b></p>
<p>Don't verify package or header digests when reading.</p>
<p><b>--nohdrchk</b></p>
<p>Don't verify database header(s) when retrieved.</p>
<p><b>--nosignature</b></p>
<p>Don't verify package or header signatures when reading.</p>
<p><b>--pipe</b> <i>CMD</i></p>
<p>Pipes the output of <b>rpm</b> to the command <i>CMD</i>.</p>
<p><b>--predefine</b>='<i>MACRO</i> <i>EXPR</i>'</p>
<p>Defines <i>MACRO</i> with value <i>EXPR</i> before loading macro files. This is a very rare special-purpose switch, use <b>--define</b> for the common macro definition needs.</p>
<p><b>--target</b> <i>PLATFORM</i></p>
<p>Use <i>PLATFORM</i> configuration instead of detecting automatically. <i>PLATFORM</i> is formed as <i>arch</i>[-<i>os</i>].</p>
<p><b>--quiet</b></p>
<p>Print as little as possible - normally only error messages will be displayed.</p>
<p><b>--rcfile</b> <i>FILELIST</i></p>
<p>Replace the default list of configuration files to be read with <i>FILELIST</i>. See <b>rpmrc Configuration</b> for details.</p>
<p><b>--root</b> <i>DIRECTORY</i></p>
<p>Use the filesystem tree rooted at <i>DIRECTORY</i> for all operations. Note that this means the database within <i>DIRECTORY</i> will be used for dependency checks and any scriptlet(s) (e.g. <b>%post</b> if installing, or <b>%prep</b> if building, a package) will be run after a <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) to <i>DIRECTORY</i>.</p><p>Note that <b>rpm</b> assumes the environment inside the root is set up by the caller, such as any mounts needed for the operation inside the root directory.</p>
<p>NSS (Name Service Switch) will <i>not</i> be used for user and group lookups in package operations. Instead, <b>rpm</b> will do its own file-based lookups using the <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) and <b><a href="/docs/linux/man/5-group/">group</a></b>(5) files in their standard locations, or those set in <b>rpm-config</b>(5), inside <i>DIRECTORY</i>. Note that, if <i>DIRECTORY</i> is <i>/</i> (the forward slash), NSS will be used as normal.</p> <p><b>--undefine</b>='<i>MACRO</i>'</p>
<p>Undefines <i>MACRO</i>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print verbose information - normally routine progress messages will be displayed. Supply more than once to increase verbosity, eg. <b>-vv</b>.</p> <h2>DEBUG OPTIONS</h2>
<p><b>--debug</b></p>
<p>Print lots of debug information.</p>
<p><b>--fsmdebug</b></p>
<p>Print debug information about payload handling.</p>
<p><b>--rpmiodebug</b></p>
<p>Print debug information about file IO.</p>
<p><b>--stats</b></p>
<p>Print runtime statistics of often used functions.</p> <h2>FTP/HTTP OPTIONS</h2>
<p>These options are deprecated. Use special purpose software such as <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) or <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) for fetching data from the internet.</p>
<p>For some operations, <b>rpm</b> can act as an FTP and/or HTTP client so that packages can be queried or installed from the internet. Package files for install, upgrade, and query operations may be specified as an <b>ftp</b> or <b>http</b> style URL:</p>
<p><i>http://HOST[:PORT]/path/to/package.rpm</i></p>
<p><i>ftp://[USER:PASSWORD]@HOST[:PORT]/path/to/package.rpm</i></p>
<p>If both the user and password are omitted, anonymous <b>ftp</b> is used.</p>
<p><b>rpm</b> allows the following options to be used with <b>http</b> and <b>ftp</b> URLs:</p>
<p><b>--httpproxy</b> <i>HOST</i></p>
<p>Use <i>HOST</i> as the proxy server for all <b>http</b> and <b>ftp</b> transfers. This option may also be specified by configuring the macro <b>%_httpproxy</b>.</p>
<p><b>--httpport</b> <i>PORT</i></p>
<p>The TCP <i>PORT</i> number to use for the <b>http</b> connection on the proxy http server instead of the default port. This option may also be specified by configuring the macro <b>%_httpport</b>.</p> <h2>ENVIRONMENT</h2>
<p><b>RPM_CONFIGDIR</b></p>
<p>Used to override the default <b>rpm</b> configuration home, typically <i>/usr/lib/rpm</i>.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>BUGS</h2>
<p>Not all options are meaningful or implemented in all the executables they show in. In particular, <b>--root</b> and the various verify-related options are only honored by <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) and <b><a href="/docs/linux/man/8-rpmdb/">rpmdb</a></b>(8).</p> <h2>FILES</h2> <h3>Database</h3> <pre>/var/lib/rpm/</pre> <h3>Temporary</h3> <pre>/var/tmp/rpm*</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-popt/">popt</a></b>(3), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) <b>rpm-config</b>(5), <b>rpm-rpmrc</b>(5), <b>rpm-macros</b>(7)</p>
