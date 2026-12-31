---
title: "apt(8)"
name: "apt"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt/"
description: "apt – command-line interface"
---

<p>apt – command-line interface</p> <h2>SYNOPSIS</h2>
<pre><code>apt [-h] [-o=config_string] [-c=config_file] [-t=target_release] [-a=architecture] {list | search | show | update | install pkg [{=pkg_version_number | /target_release}]... | remove pkg... | upgrade | full-upgrade | edit-sources | {-v | --version} | {-h | --help}}</code></pre><h2>DESCRIPTION</h2>
<p><b>apt</b> provides a high-level commandline interface for the package management system. It is intended as an end user interface and enables some options better suited for interactive usage by default compared to more specialized APT tools like <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) and <b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8).</p>
<p>Much like <b>apt</b> itself, its manpage is intended as an end user interface and as such only mentions the most used commands and options partly to not duplicate information in multiple places and partly to avoid overwhelming readers with a cornucopia of options and details.</p>
<p><b>update</b> (<b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8))</p>
<p><b>update</b> is used to download package information from all configured sources. Other commands operate on this data to e.g. perform package upgrades or search in and display details about all packages available for installation.</p>
<p><b>upgrade</b> (<b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8))</p>
<p><b>upgrade</b> is used to install available upgrades of all packages currently installed on the system from the sources configured via <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5). New packages will be installed if required to satisfy dependencies, but existing packages will never be removed. If an upgrade for a package requires the removal of an installed package the upgrade for this package isn't performed.</p><p>When a package is supplied as an argument, the package will be installed prior to the upgrade action.</p> <p><b>full-upgrade</b> (<b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8))</p>
<p>full-upgrade performs the function of upgrade but will remove currently installed packages if this is needed to upgrade the system as a whole.</p><p>When a package is supplied as an argument, the package will be installed prior to the upgrade action.</p> <p><b>install</b>, <b>reinstall</b>, <b>remove</b>, <b>purge</b> (<b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8))</p>
<p>Performs the requested action on one or more packages specified via <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) or exact match. The requested action can be overridden for specific packages by appending a plus (+) to the package name to install this package or a minus (-) to remove it.</p><p>A specific version of a package can be selected for installation by following the package name with an equals (=) and the version of the package to select. Alternatively the version from a specific release can be selected by following the package name with a forward slash (/) and codename (trixie, forky, sid ...) or suite name (stable, testing, unstable). This will also select versions from this release for dependencies of this package if needed to satisfy the request.</p>
<p>Removing a package removes all packaged data, but leaves usually small (modified) user configuration files behind, in case the remove was an accident. Just issuing an installation request for the accidentally removed package will restore its function as before in that case. On the other hand you can get rid of these leftovers by calling <b>purge</b> even on already removed packages. Note that this does not affect any data or configuration stored in your home directory.</p> <p><b>autoremove</b> (<b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8))</p>
<p>autoremove is used to remove packages that were automatically installed to satisfy dependencies for other packages and are now no longer needed as dependencies changed or the package(s) needing them were removed in the meantime.</p><p>You should check that the list does not include applications you have grown to like even though they were once installed just as a dependency of another package. You can mark such a package as manually installed by using <b><a href="/docs/linux/man/8-apt-mark/">apt-mark</a></b>(8). Packages which you have installed explicitly via <b>install</b> are also never proposed for automatic removal.</p> <p><b>satisfy</b> (<b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8))</p>
<p><b>satisfy</b> satisfies dependency strings, as used in Build-Depends. It also handles conflicts, by prefixing an argument with &quot;Conflicts: &quot;.</p><p>Example: apt satisfy &quot;foo, bar (&gt;= 1.0)&quot; &quot;Conflicts: baz, fuzz&quot;</p> <p><b>why, why-not</b></p>
<p>These commands print the reasoning path from the solver. They are similar to the equivalent aptitude commands for many use cases, but are different in that they print the actual reason the solver picked rather than the potential strongest path.</p><p>The <b>why</b> command determines why an installed package is installed. This provides reasonable feedback as to why an automatically installed package is installed; for a manually installed package no other reason is given. If the package is not installed, no reason can be determined.</p>
<p>The <b>why-not</b> command determines why a package was determined to not be installable. This may not always yield a result, even if a package is uninstallable.</p>
<p>Both commands take a single argument, the name of a package.</p> <p><b>search</b> (<b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8))</p>
<p><b>search</b> can be used to search for the given <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7) term(s) in the list of available packages and display matches. This can e.g. be useful if you are looking for packages having a specific feature. If you are looking for a package including a specific file try <b><a href="/docs/linux/man/1-apt-file/">apt-file</a></b>(1).</p>
<p><b>show</b> (<b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8))</p>
<p>Show information about the given package(s) including its dependencies, installation and download size, sources the package is available from, the description of the packages content and much more. It can e.g. be helpful to look at this information before allowing <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) to remove a package or while searching for new packages to install.</p>
<p><b>list</b></p>
<p><b>list</b> is somewhat similar to <b>dpkg-query --list</b> in that it can display a list of packages satisfying certain criteria. It supports <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) patterns for matching package names, <b><a href="/docs/linux/man/7-apt-patterns/">apt-patterns</a></b>(7), as well as options to list installed (<b>--installed</b>), upgradeable (<b>--upgradeable</b>) or all available (<b>--all-versions</b>) versions.</p>
<p><b>edit-sources</b> (work-in-progress)</p>
<p>edit-sources lets you edit your <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) files in your preferred text editor while also providing basic sanity checks.</p>
<p><b>showsrc, depends, rdepends, policy</b> (summarised in <b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8))</p>

<p><b>source, build-dep, download, changelog, clean, distclean, autoclean</b> (summarised in <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8))</p>
 <h2>SCRIPT USAGE AND DIFFERENCES FROM OTHER APT TOOLS</h2>
<p>The <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) commandline is designed as an end-user tool and it may change behavior between versions. While it tries not to break backward compatibility this is not guaranteed either if a change seems beneficial for interactive use.</p>
<p>All features of <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) are available in dedicated APT tools like <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) and <b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8) as well. <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) just changes the default value of some options (see <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) and specifically the Binary scope). So you should prefer using these commands (potentially with some additional options enabled) in your scripts as they keep backward compatibility as much as possible.</p> <h2>OPTIONS</h2>
<p>All command line options may be set using the configuration file, the descriptions indicate the configuration option to set. For boolean options you can override the config file by using something like <b>-f-</b>,<b>--no-f</b>, <b>-f=no</b> or several other variations.</p>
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
<p>Turn colors on or off. Colors are on by default on supported terminals for <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) and can also be disabled using the <b>NO_COLOR</b> or <b>APT_NO_COLOR</b> environment variables, or further configured by the <b>APT::Color</b> configuration option and scope, see <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for information on that.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8), <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5), <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5), <b><a href="/docs/linux/man/8-apt-config/">apt-config</a></b>(8), <b><a href="/docs/linux/man/7-apt-patterns/">apt-patterns</a></b>(7), The APT User's guide in /usr/share/doc/apt-doc/, <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5), the APT Howto.</p> <h2>DIAGNOSTICS</h2>
<p><b>apt</b> returns zero on normal operation, decimal 100 on error.</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[1]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHOR</h2>
<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
