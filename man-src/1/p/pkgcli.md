---
title: "pkgcli(1)"
name: "pkgcli"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkgcli/"
description: "pkgcli – command-line client for PackageKit"
---

<p>pkgcli – command-line client for PackageKit</p> <h2>SYNOPSIS</h2>
<pre><code>pkgcli [GLOBAL-OPTIONS...] COMMAND [COMMAND-OPTIONS...] [ARGUMENTS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pkgcli</b> is a command line client for PackageKit, a distribution-neutral interface to the operating system's package manager. It provides a set of subcommands for querying and managing software packages, repositories and transaction history.</p>
<p>Use <b>pkgcli</b> <b>--help</b> to get a list of available commands, and <b>pkgcli</b> <i>COMMAND</i> <b>--help</b> for command-specific help.</p> <h2>GLOBAL OPTIONS</h2>
<p>The following options are parsed before the command name and affect most subcommands:</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show the <b>pkgcli</b> version and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show generic help and a list of available commands.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Only provide minimal output.</p>
<p><b>--verbose</b></p>
<p>Show more detailed and debug-style output.</p>
<p><b>--json</b></p>
<p>Output results in JSON format suitable for consumption by other tools. Output is generated in the JSONL (JSON Lines) format, with one JSON object per line.</p>
<p><b>--no-color</b></p>
<p>Disable colored terminal output. This is also enabled when the <b>NO_COLOR</b> environment variable is set.</p>
<p><b>-y</b>, <b>--yes</b></p>
<p>Answer “yes” to all questions and run in non-interactive mode.</p>
<p><b>-f</b>, <b>--filter</b>=<i>FILTER</i></p>
<p>Apply one or more filters when querying packages, such as restricting results to installed or available packages. You can view all supported filter options by running <b>pkgcli organization</b>.</p>
<p><b>-n</b>, <b>--background</b></p>
<p>Hint that the command is not urgent and may use idle network bandwidth and power-saving settings where supported.</p> <h2>COMMANDS</h2>
<p>The following commands are available:</p>
<p><b>backend</b></p>
<p>Display information about the PackageKit backend currently in use, including the backend name, version, and the roles it supports.</p>
<p><b>history</b></p>
<p>Show a list of recent package management transactions (like installation, removal, and update operations performed on the system).</p>
<p><b>search</b></p>
<p>Search for packages matching a given pattern. The first argument may optionally be one of name, details, file or group, to limit the search to the selected domain. If only one argument is given, a search across package details (name, summary, and description) is performed.</p>
<p><b>list</b></p>
<p>List packages, optionally filtered by installation status or name pattern. Use with <b>--filter</b> to show only installed, available, or other categories of packages.</p>
<p><b>show</b></p>
<p>Display detailed information about one or more packages, including version, size, description, license, and repository information.</p>
<p><b>list-depends</b></p>
<p>List all packages that the specified package depends on. Use the <b>--recursive</b> flag to list dependencies of the entire chain.</p>
<p><b>list-requiring</b></p>
<p>List packages that depend on or require the specified package.</p>
<p><b>what-provides</b></p>
<p>Find and list packages that provide a given capability, shared library, or file path.</p>
<p><b>files</b></p>
<p>Display a list of all files contained in the specified package.</p>
<p><b>list-updates</b></p>
<p>List all available package updates for installed software.</p>
<p><b>show-update</b></p>
<p>Display detailed information about a specific update, including changelog entries, security advisories, and other update metadata.</p>
<p><b>resolve</b></p>
<p>Resolve package names or identifiers to their package state, showing whether they are installed, available, or unavailable.</p>
<p><b>organization</b></p>
<p>Display available package filters (such as installed, available, newest), groups (such as system, development, graphics), and categories that can be used to query packages.</p>
<p><b>show-os-upgrade</b></p>
<p>Check for and display information about available operating system or distribution upgrades, such as upgrades to a newer OS release.</p>
<p><b>last-time</b></p>
<p>Show the elapsed time since the last transaction of a specified role occurred, such as the last package update or cache refresh.</p>
<p><b>refresh</b></p>
<p>Refresh the local package metadata cache by downloading the latest package information from configured repositories. This should be run before checking for updates or searching for new packages.</p>
<p><b>install</b></p>
<p>Install one or more packages by name, or install local package files if a path is provided instead of a package name.</p>
<p><b>remove</b></p>
<p>Remove one or more installed packages from the system. This may also remove dependent packages if they are no longer needed. Use with the --autoremove option to clean up unused packages as well.</p>
<p><b>update</b></p>
<p>Install available updates for all installed packages on the system, or for specific packages if specified as arguments.</p>
<p><b>upgrade</b></p>
<p>Perform a system upgrade to newer package versions or a new distribution release. This may involve major version updates and significant changes.</p>
<p><b>download</b></p>
<p>Download package files to the local system without installing them. This is useful for offline installation or package inspection.</p>
<p><b>offline-update</b></p>
<p>Prepare, trigger, cancel, or inspect offline system updates. Offline updates are applied during system boot before the desktop environment starts, allowing critical system packages to be updated safely.</p>
<p><b>install-sig</b></p>
<p>Install a cryptographic signature for a package to verify its authenticity and integrity.</p>
<p><b>repair</b></p>
<p>Attempt to automatically repair problems with the package management system, such as broken dependencies, corrupted databases, or interrupted transactions.</p>
<p><b>quit</b></p>
<p>Request the PackageKit daemon to terminate gracefully after completing any ongoing operations. The daemon will restart automatically when needed.</p>
<p><b>repo-list</b></p>
<p>Display a list of all configured software repositories, showing their identifiers, descriptions, and enabled/disabled status.</p>
<p><b>repo-enable</b></p>
<p>Enable a previously disabled repository, allowing packages from that repository to be installed and updated.</p>
<p><b>repo-disable</b></p>
<p>Disable a repository, preventing packages from that source from being installed or updated while keeping the repository configuration.</p>
<p><b>repo-remove</b></p>
<p>Completely remove a repository from the system configuration. This is permanent and the repository will need to be re-added if needed later. Takes a repository-ID as parameter.</p>
<p><b>monitor</b></p>
<p>Monitor and display real-time PackageKit transaction events and status changes on the bus. This is useful for debugging or observing package management activity.</p>
<p>Use <b>pkgcli</b> <i>COMMAND</i> <b>--help</b> for detailed usage information including supported options and arguments for each command.</p> <h2>EXIT STATUS</h2>
<p>The following exit codes are used by <b>pkgcli</b>:</p>
<p>0</p>
<p>The command completed successfully.</p>
<p>1</p>
<p>A non-specific error occurred.</p>
<p>2</p>
<p>Invalid syntax or command-line options were supplied.</p>
<p>3</p>
<p>Insufficient permissions to perform the requested operation.</p>
<p>4</p>
<p>Required information or packages could not be found.</p>
<p>5</p>
<p>The transaction failed.</p>
<p>Additional exit codes may be used for more specific failure conditions by individual commands.</p> <h2>ENVIRONMENT</h2>
<p><b>NO_COLOR</b></p>
<p>When set to any non-empty value, disables colored output, equivalent to passing <b>--no-color</b>.</p> <h2>EXAMPLES</h2>
<p>Search for packages related to text editors</p>
<p><b>pkgcli search editor</b></p>
<p>Search only in package names</p>
<p><b>pkgcli search name python3</b></p>
<p>Show detailed information about a package</p>
<p><b>pkgcli show nano</b></p>
<p>Install a package non-interactively</p>
<p><b>pkgcli --yes install nano</b></p>
<p>List all installed packages</p>
<p><b>pkgcli --filter=installed list</b></p>
<p>Check for available updates</p>
<p><b>pkgcli refresh &amp;&amp; pkgcli list-updates</b></p>
<p>List dependencies of a package</p>
<p><b>pkgcli list-depends inkscape</b></p>
<p>Find which package provides the AV1 GStreamer codec</p>
<p><b>pkgcli what-provides &quot;gstreamer1(decoder-video/x-av1)&quot;</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-appstreamcli/">appstreamcli</a></b>(1), and the PackageKit documentation at <b>https://www.freedesktop.org/software/PackageKit/</b>.</p> <h2>AUTHORS</h2>
<p><b>Matthias Klumpp</b> &lt;matthias@tenstral.net&gt;</p>
<p>Developer</p>
<p><b>Richard Hughes</b> &lt;richard@hughsie.com&gt;</p>
<p>Developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2012-2026 Matthias Klumpp</p>
