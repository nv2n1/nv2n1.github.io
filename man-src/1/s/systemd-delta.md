---

title: "systemd-delta(1)"
name: "systemd-delta"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-delta/"
description: "systemd-delta – Find overridden configuration files"
---

<p>systemd-delta – Find overridden configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>systemd-delta [OPTIONS...] [PREFIX |
    PREFIX/SUFFIX | SUFFIX...]</code></pre><h2>DESCRIPTION</h2>
<p><b>systemd-delta</b> may be used to identify and compare configuration files that override other configuration files. Files in /etc/ have highest priority, files in /run/ have the second highest priority, ..., files in /usr/lib/ have lowest priority. Files in a directory with higher priority override files with the same name in directories of lower priority. In addition, certain configuration files can have &quot;.d&quot; directories which contain &quot;drop-in&quot; files with configuration snippets which augment the main configuration file. &quot;Drop-in&quot; files can be overridden in the same way by placing files with the same name in a directory of higher priority (except that, in case of &quot;drop-in&quot; files, both the &quot;drop-in&quot; file name and the name of the containing directory, which corresponds to the name of the main configuration file, must match). For a fuller explanation, see <b>systemd.unit</b>(5).</p>
<p>The command line argument will be split into a prefix and a suffix. Either is optional. The prefix must be one of the directories containing configuration files (/etc/, /run/, /usr/lib/, ...). If it is given, only overriding files contained in this directory will be shown. Otherwise, all overriding files will be shown. The suffix must be a name of a subdirectory containing configuration files like tmpfiles.d, sysctl.d or systemd/system. If it is given, only configuration files in this subdirectory (across all configuration paths) will be analyzed. Otherwise, all configuration files will be analyzed. If the command line argument is not given at all, all configuration files will be analyzed. See below for some examples.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-t</b>, <b>--type=</b></p>
<p>When listing the differences, only list those that are asked for. The list itself is a comma-separated list of desired difference types.</p><p>Recognized types are:</p>
<p><i>masked</i></p>
<p>Show masked files</p>
<p><i>equivalent</i></p>
<p>Show overridden files that while overridden, do not differ in content.</p>
<p><i>redirected</i></p>
<p>Show files that are redirected to another.</p>
<p><i>overridden</i></p>
<p>Show overridden, and changed files.</p>
<p><i>extended</i></p>
<p>Show *.conf files in drop-in directories for units.</p><p>Added in version 205.</p> <p><i>unchanged</i></p>
<p>Show unmodified files too.</p>
 <p><b>--diff=</b></p>
<p>When showing modified files, when a file is overridden show a diff as well. This option takes a boolean argument. If omitted, it defaults to <b>true</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p> <h2>EXAMPLES</h2>
<p>To see all local configuration:</p>
 <pre>systemd-delta</pre> <p>To see all runtime configuration:</p>
 <pre>systemd-delta /run</pre> <p>To see all system unit configuration changes:</p>
 <pre>systemd-delta systemd/system</pre> <p>To see all runtime &quot;drop-in&quot; changes for system units:</p>
 <pre>systemd-delta --type=extended /run/systemd/system</pre> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>systemd.unit</b>(5)</p>
