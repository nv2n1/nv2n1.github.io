---

title: "dpkg-checkbuilddeps(1)"
name: "dpkg-checkbuilddeps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-checkbuilddeps/"
description: "dpkg-checkbuilddeps – check build dependencies and conflicts"
---

<p>dpkg-checkbuilddeps – check build dependencies and conflicts</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-checkbuilddeps [option...] [control-file]</code></pre><h2>DESCRIPTION</h2>
<p>This program checks the installed packages in the system against the build dependencies and build conflicts listed in the control file. If any are not met, it displays them and exits with a nonzero return code.</p>
<p>By default, <b>debian/control</b> is read, but an alternate control filename may be specified on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--admindir=</b><i>dir</i></dt> 
<dd>Change the location of the <b>dpkg</b> database (since dpkg 1.14.0). The default location is <i>/var/lib/dpkg</i>.</dd> 
<dt><b>-A</b></dt> 
<dd>Ignore <b>Build-Depends-Arch</b> and <b>Build-Conflicts-Arch</b> lines (since dpkg 1.16.4). Use when only arch-indep packages will be built, or combine with <b>-B</b> when only a source package is to be built.</dd> 
<dt><b>-B</b></dt> 
<dd>Ignore <b>Build-Depends-Indep</b> and <b>Build-Conflicts-Indep</b> lines. Use when only arch-dep packages will be built, or combine with <b>-A</b> when only a source package is to be built.</dd> 
<dt><b>-I</b></dt> 
<dd>Ignore built-in build depends and conflicts (since dpkg 1.18.2). These are implicit dependencies that are usually required on a specific distribution, the so called Build-Essential package set.</dd> 
<dt><b>-d</b> <i>build-depends-string</i></dt> 
 
<dt><b>-c</b> <i>build-conflicts-string</i></dt> 
<dd>Use the given build dependencies/conflicts instead of those contained in the <i>debian/control</i> file (since dpkg 1.14.17).</dd> 
<dt><b>-a</b> <i>arch</i></dt> 
<dd>Check build dependencies/conflicts assuming that the package described in the control file is to be built for the given host architecture instead of the architecture of the current system (since dpkg 1.16.2).</dd> 
<dt><b>-P</b> <i>profile</i>[<b>,</b>...]</dt> 
<dd>Check build dependencies/conflicts assuming that the package described in the control file is to be built for the given build profile(s) (since dpkg 1.17.2). The argument is a comma-separated list of profile names.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DEB_HOST_ARCH</b></dt> 
<dd>Sets the host architecture. This affects the dependency resolution logic, which might then not match what the system dpkg considers satisfiable.</dd> 
<dt><b>DEB_BUILD_PROFILES</b></dt> 
<dd>If set, it will be used as the active build profile(s) for the package being built. It is a space separated list of profile names. Overridden by the <b>-P</b> option.</dd> 
<dt><b>DPKG_COLORS</b></dt> 
<dd>Sets the color mode (since dpkg 1.18.5). The currently accepted values are: <b>auto</b> (default), <b>always</b> and <b>never</b>.</dd> 
<dt><b>DPKG_NLS</b></dt> 
<dd>If set, it will be used to decide whether to activate Native Language Support, also known as internationalization (or i18n) support (since dpkg 1.19.0). The accepted values are: <b>0</b> and <b>1</b> (default).</dd>
</dl>
