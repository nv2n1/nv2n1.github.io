---
title: "systemd-sysctl(8)"
name: "systemd-sysctl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-sysctl/"
description: "systemd-sysctl.service, systemd-sysctl – Configure kernel parameters at boot"
---

<p>systemd-sysctl.service, systemd-sysctl – Configure kernel parameters at boot</p> <h2>SYNOPSIS</h2>
<p>/usr/lib/systemd/systemd-sysctl [OPTIONS...] [CONFIGFILE...]</p><p>systemd-sysctl.service</p><h2>DESCRIPTION</h2>
<p>systemd-sysctl.service is an early boot service that configures <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8) kernel parameters by invoking <b>/usr/lib/systemd/systemd-sysctl</b>.</p>
<p>When invoked with no arguments, <b>/usr/lib/systemd/systemd-sysctl</b> applies all directives from configuration files listed in <b>sysctl.d</b>(5). When invoked with positional arguments, the configuration specified by the command line arguments is executed. If the string &quot;-&quot; is specified instead of a filename, the configuration is read from standard input. If the argument is a file name (without any slashes), all configuration directories are searched for a matching file and the file found that has the highest priority is executed. If the argument is a path, that file is used directly without searching the configuration directories for any other matching file.</p>
<p>In addition, <b>--prefix=</b> option may be used to limit which sysctl settings are applied.</p>
<p>See <b>sysctl.d</b>(5) for information about the configuration of sysctl settings. After sysctl configuration is changed on disk, it must be written to the files in /proc/sys/ before it takes effect. It is possible to update specific settings, or simply to reload all configuration, see Examples below.</p> <h2>OPTIONS</h2>
<p><b>--prefix=</b></p>
<p>Only apply rules with the specified prefix.</p><p>Added in version 230.</p> <p><b>--strict</b></p>
<p>Always return non-zero exit code on failure (including invalid sysctl variable name and insufficient permissions), unless the sysctl variable name is prefixed with a &quot;-&quot; character.</p><p>Added in version 252.</p> <p><b>--inline</b></p>
<p>Treat each positional argument as a separate configuration line instead of a file name. When specified, at least one positional argument must be specified.</p><p>Added in version 259.</p> <p><b>--cat-config</b></p>
<p>Copy the contents of config files to standard output. Before each file, the filename is printed as a comment.</p>
<p><b>--tldr</b></p>
<p>Copy the contents of config files to standard output. Only the &quot;interesting&quot; parts of the configuration files are printed, comments and empty lines are skipped. Before each file, the filename is printed as a comment.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>CREDENTIALS</h2>
<p><b>systemd-sysctl</b> supports the service credentials logic as implemented by <i>ImportCredential=</i>/<i>LoadCredential=</i>/<i>SetCredential=</i> (see <b>systemd.exec</b>(5) for details). The following credentials are used when passed in:</p>
<p><i>sysctl.extra</i></p>
<p>The contents of this credential may contain additional lines to operate on. The credential contents should follow the same format as any other sysctl.d/ drop-in configuration file. If this credential is passed it is processed after all of the drop-in files read from the file system. The settings configured in the credential hence take precedence over those in the file system.</p><p>Added in version 252.</p> <p>Note that by default the systemd-sysctl.service unit file is set up to inherit the &quot;sysctl.extra&quot; credential from the service manager.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Reset all sysctl settings</b></p>
 <pre>systemctl restart systemd-sysctl</pre> <p><b>Example 2. View coredump handler configuration</b></p>
 <pre># sysctl kernel.core_pattern
kernel.core_pattern = |/usr/libexec/abrt-hook-ccpp %s %c %p %u %g %t %P %I</pre> <p><b>Example 3. Update coredump handler configuration</b></p>
 <pre># /usr/lib/systemd/systemd-sysctl --prefix kernel.core_pattern</pre> <p>This searches all the directories listed in <b>sysctl.d</b>(5) for configuration files and writes /proc/sys/kernel/core_pattern.</p>
<p><b>Example 4. Update coredump handler configuration according to a specific file</b></p>
 <pre># /usr/lib/systemd/systemd-sysctl 50-coredump.conf</pre> <p>This applies all the settings found in 50-coredump.conf. Either /etc/sysctl.d/50-coredump.conf, or /run/sysctl.d/50-coredump.conf, or /usr/lib/sysctl.d/50-coredump.conf will be used, in the order of preference.</p>
<p>See <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8) for various ways to directly apply sysctl settings.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sysctl.d</b>(5), <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8)</p>
