---
title: "dpkg-depcheck(1)"
name: "dpkg-depcheck"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpkg-depcheck/"
description: "dpkg-depcheck – determine packages used to execute a command"
---

<p>dpkg-depcheck – determine packages used to execute a command</p> <h2>SYNOPSIS</h2>
<pre><code>dpkg-depcheck [options] command</code></pre><h2>DESCRIPTION</h2>
<p>This program runs the specified command under <b>strace</b> and then determines and outputs the packages used in the process. The list can be trimmed in various ways as described in the options below. A good example of this program would be the command <b>dpkg-depcheck -b</b> <b>debian/rules build</b>, which would give a good first approximation to the Build-Depends line needed by a Debian package. Note, however, that this does <i>not</i> give any direct information on versions required or architecture-specific packages.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Report all packages used to run <i>command</i>. This is the default behaviour. If used in conjunction with <b>-b</b>, <b>-d</b> or <b>-m</b>, gives additional information on those packages skipped by these options.</dd> 
<dt><b>-b</b>, <b>--build-depends</b></dt> 
<dd>Do not report any build-essential or essential packages used, or any of their (direct or indirect) dependencies.</dd> 
<dt><b>-d</b>, <b>--ignore-dev-deps</b></dt> 
<dd>Do not show packages used which are direct dependencies of <i>-dev</i> packages used. This implies <b>-b</b>.</dd> 
<dt><b>-m</b>, <b>--min-deps</b></dt> 
<dd>Output a minimal set of packages needed, taking into account direct dependencies. Using <b>-m</b> implies <b>-d</b> and also <b>-b</b>.</dd> 
<dt><b>-C</b>, <b>--C-locale</b></dt> 
<dd>Run <i>command</i> with the C locale.</dd> 
<dt><b>--no-C-locale</b></dt> 
<dd>Don't change locale when running <i>command</i>.</dd> 
<dt><b>-l</b>, <b>--list-files</b></dt> 
<dd>Also report the list of files used in each package.</dd> 
<dt><b>--no-list-files</b></dt> 
<dd>Do not report the files used in each package. Cancels a <b>-l</b> option.</dd> 
<dt><b>-o</b>, <b>--output=</b><i>FILE</i></dt> 
<dd>Output the package diagnostics to <i>FILE</i> instead of stdout.</dd> 
<dt><b>-O</b>, <b>--strace-output=</b><i>FILE</i></dt> 
<dd>Write the <b>strace</b> output to <i>FILE</i> when tracing <i>command</i> instead of using a temporary file.</dd> 
<dt><b>-I</b>, <b>--strace-input=</b><i>FILE</i></dt> 
<dd>Get <b>strace</b> output from <i>FILE</i> instead of tracing <i>command</i>; <b>strace</b> must have be run with the <b>-f -q</b> options for this to work.</dd> 
<dt><b>-f</b>, <b>--features=</b><i>LIST</i></dt> 
<dd>Enable or disabled features given in the comma-separated <i>LIST</i> as follows. A feature is enabled with <i>+feature</i> or just <i>feature</i> and disabled with <i>-feature</i>. The currently recognised features are:</dd>
</dl> <dl> 
<dt><b>warn-local</b></dt> 
<dd>Warn if files in <i>/usr/local</i> or <i>/var/local</i> are used. Enabled by default.</dd> 
<dt><b>discard-check-version</b></dt> 
<dd>Discards <i>execve</i> when only a <i>--version</i> argument is given to the program; this works around some configure scripts that check for binaries they don't actually use. Enabled by default.</dd> 
<dt><b>trace-local</b></dt> 
<dd>Also try to identify files which are accessed in <i>/usr/local</i> and <i>/var/local</i>. Not usually very useful, as Debian does not place files in these directories. Disabled by default.</dd> 
<dt><b>catch-alternatives</b></dt> 
<dd>Warn about access to files controlled by the Debian <i>alternatives</i> mechanism. Enabled by default.</dd> 
<dt><b>discard-sgml-catalogs</b></dt> 
<dd>Discards access to SGML catalogs; some SGML tools read all the registered catalogs at startup. Files matching the regexp /usr/share/sgml/.*\.cat are recognised as catalogs. Enabled by default.</dd>
</dl> <dl> 
<dt><b>--no-conf</b>, <b>--noconf</b></dt> 
<dd>Do not read any configuration files. This can only be used as the first option given on the command-line.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version and copyright information and exit.</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced in that order to set configuration variables. Command line options can be used to override configuration file settings. Environment variable settings are ignored for this purpose. The currently recognised variable is:</p>
<dl> 
<dt><b>DPKG_DEPCHECK_OPTIONS</b></dt> 
<dd>These are options which are parsed before the command-line options. For example,</dd>
<dd>DPKG_DEPCHECK_OPTIONS=&quot;-b -f-catch-alternatives&quot;</dd> 
 
<dd>which passes these options to <b>dpkg-depcheck</b> before any command-line options are processed. You are advised not to try tricky quoting, because of the vagaries of shell quoting!</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/1-strace/">strace</a></b>(1), <b>devscripts.conf</b>(5), <b>update-alternatives</b>(8)</p> <h2>COPYING</h2>
<p>Copyright 2001 Bill Allombert &lt;ballombe@debian.org&gt;. Modifications copyright 2002,2003 Julian Gilbey &lt;jdg@debian.org&gt;. <b>dpkg-depcheck</b> is free software, covered by the GNU General Public License, version 2 or (at your option) any later version, and you are welcome to change it and/or distribute copies of it under certain conditions. There is absolutely no warranty for <b>dpkg-depcheck</b>.</p>
