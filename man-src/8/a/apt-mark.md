---
title: "apt-mark(8)"
name: "apt-mark"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-mark/"
description: "apt-mark – show, set and unset various settings for a package"
---

<p>apt-mark – show, set and unset various settings for a package</p> <h2>SYNOPSIS</h2>
<p>apt-mark {-f=filename | {auto | manual} pkg... | {showauto | showmanual} [pkg...] } | {-v | --version} | {-h | --help}</p><p>apt-mark {hold | unhold | install | remove | purge} pkg... | {showhold | showinstall | showremove | showpurge} [pkg...]</p><h2>DESCRIPTION</h2>
<p><b>apt-mark</b> can be used as a unified front-end to set various settings for a package, such as marking a package as being automatically/manually installed or changing <b>dpkg</b> selections such as hold, install, deinstall and purge which are respected e.g. by <b>apt-get dselect-upgrade</b> or <b>aptitude</b>.</p> <h2>AUTOMATICALLY AND MANUALLY INSTALLED PACKAGES</h2>
<p>When you request that a package is installed, and as a result other packages are installed to satisfy its dependencies, the dependencies are marked as being automatically installed, while the package you installed explicitly is marked as manually installed. Once an automatically installed package is no longer depended on by any manually installed package it is considered no longer needed and e.g. <b>apt-get</b> or <b>aptitude</b> will at least suggest removing them.</p>
<p><b>auto</b></p>
<p>auto is used to mark a package as being automatically installed, which will cause the package to be removed when no more manually installed packages depend on this package.</p>
<p><b>manual</b></p>
<p>manual is used to mark a package as being manually installed, which will prevent the package from being automatically removed if no other packages depend on it.</p>
<p><b>minimize-manual</b></p>
<p>minimize-manual is used to mark (transitive) dependencies of metapackages as automatically installed. This can be used after an installation for example, to minimize the number of manually installed packages; or continuously on systems managed by system configuration metapackages.</p>
<p><b>showauto</b></p>
<p>showauto is used to print a list of automatically installed packages with each package on a new line. All automatically installed packages will be listed if no package is given. If packages are given only those which are automatically installed will be shown.</p>
<p><b>showmanual</b></p>
<p>showmanual can be used in the same way as showauto except that it will print a list of manually installed packages instead.</p> <h3>Options</h3>
<p><b>-f=</b><b></b><i>filename</i>, <b>--file=</b><b></b><i>filename</i></p>
<p>Read/Write package stats from the filename given with the parameter <i>filename</i> instead of from the default location, which is extended_states in the directory defined by the Configuration Item: Dir::State.</p> <h2>PREVENT CHANGES FOR A PACKAGE</h2>
<p><b>hold</b></p>
<p>hold is used to mark a package as held back, which will prevent the package from being automatically installed, upgraded or removed.</p>
<p><b>unhold</b></p>
<p>unhold is used to cancel a previously set hold on a package to allow all actions again.</p>
<p><b>showhold</b></p>
<p>showhold is used to print a list of packages on hold in the same way as for the other show commands.</p> <h2>SCHEDULE PACKAGES FOR INSTALL, REMOVE AND PURGE</h2>
<p>Some front-ends like <b>apt-get dselect-upgrade</b> can be used to apply previously scheduled changes to the install state of packages. Such changes can be scheduled with the <b>install</b>, <b>remove</b> (also known as <b>deinstall</b>) and <b>purge</b> commands. Packages with a specific selection can be displayed with <b>showinstall</b>, <b>showremove</b> and <b>showpurge</b> respectively. More information about these so called dpkg selections can be found in <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1).</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Show a short usage summary.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show the program version.</p>
<p><b>--audit</b></p>
<p>Show audit (and notice) messages. This overrides the quiet option, but only for notice messages, not progress ones.</p>
<p><b>-c</b>, <b>--config-file</b></p>
<p>Configuration File; Specify a configuration file to use. The program will read the default configuration file and then this configuration file. If configuration settings need to be set before the default configuration files are parsed specify a file with the <b>APT_CONFIG</b> environment variable. See <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for syntax information.</p>
<p><b>-o</b>, <b>--option</b></p>
<p>Set a Configuration Option; This will set an arbitrary configuration option. The syntax is <b>-o Foo::Bar=bar</b>. <b>-o</b> and <b>--option</b> can be used multiple times to set different options.</p>
<p><b>--cli-version</b></p>
<p>Requests a specific CLI version. This is a pattern that takes a MAJOR.MINOR version. You may omit the MINOR version, in which case the latest supported minor level will be used.</p><p>Version tracks are presented as follows: The version 3.2 has equivalent versions 0.32, 1.22, and 2.12, implementing new features for their specified major versions.</p>
<p>A special case is the X.9 version pattern: A version like 2.9 is followed by 3.0, but 2.10 follows directly on 2.8; given that we use odd version numbers as development series (2.9 is the 3.0 development series).</p>
<p>This feature has been introduced in APT 3.1.10, and replaces the binary-specific configuration. You may use the <b>APT::Version</b> to similar effect on older binaries, for example, use <b>-o APT::Version=2</b> to make <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) behave like the 2.x series.</p>
<p>The default value is the current APT version for <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) and 0.(10 * major + minor) for the classic commands. The 0.X series is soft-deprecated and the other commands will roll over to the 2.x series in the future.</p> <p><b>--no-color</b>, <b>--color</b></p>
<p>Turn colors on or off. Colors are on by default on supported terminals for <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) and can also be disabled using the <b>NO_COLOR</b> or <b>APT_NO_COLOR</b> environment variables, or further configured by the <b>APT::Color</b> configuration option and scope, see <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for information on that.</p> <h2>FILES</h2>
<p>/var/lib/apt/extended_states</p>
<p>Status list of auto-installed packages. Configuration Item: Dir::State::extended_states.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b>aptitude</b>(8), <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5)</p> <h2>DIAGNOSTICS</h2>
<p><b>apt-mark</b> returns zero on normal operation, non-zero on error.</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[1]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHORS</h2>
<p><b>Mike O'Connor</b></p>

<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
