---
title: "debrsign(1)"
name: "debrsign"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debrsign/"
description: "debrsign – remotely sign a Debian .changes and .dsc file pair using SSH"
---

<p>debrsign – remotely sign a Debian .changes and .dsc file pair using SSH</p> <h2>SYNOPSIS</h2>
<pre><code>debrsign [options] [user@]remotehost [changes-file|dsc-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>debrsign</b> takes either an unsigned <i>.dsc</i> file or an unsigned <i>.changes</i> file and the associated unsigned <i>.dsc</i> file (found by replacing the architecture name and <i>.changes</i> by <i>.dsc</i>) if it appears in the <i>.changes</i> file and signs them by copying them to the remote machine using <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) and remotely running <b>debsign</b>(1) on that machine. All options not listed below are passed to the <b>debsign</b> program on the remote machine.</p>
<p>If a <i>.changes</i> or <i>.dsc</i> file is specified, it is signed, otherwise, <i>debian/changelog</i> is parsed to determine the name of the <i>.changes</i> file to look for in the parent directory.</p>
<p>This utility is useful if a developer must build a package on one machine where it is unsafe to sign it; they need then only transfer the small <i>.dsc</i> and <i>.changes</i> files to a safe machine and then use the <b>debsign</b> program to sign them before transferring them back. This program automates this process.</p>
<p>To do it the other way round, that is to connect to an unsafe machine to download the <i>.dsc</i> and <i>.changes</i> files, to sign them locally and then to transfer them back, see the <b>debsign</b>(1) program, which can do this task.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-S</b></dt> 
<dd>Look for a source-only <i>.changes</i> file instead of a binary-build <i>.changes</i> file.</dd> 
<dt><b>-a</b><i>debian-architecture</i>, <b>-t</b><i>GNU-system-type</i></dt> 
<dd>See <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1) for a description of these options. They affect the search for the <i>.changes</i> file. They are provided to mimic the behaviour of <b>dpkg-buildpackage</b> when determining the name of the <i>.changes</i> file.</dd> 
<dt><b>--multi</b></dt> 
<dd>Multiarch <i>.changes</i> mode: This signifies that <b>debrsign</b> should use the most recent file with the name pattern <i>package_version_*+*.changes</i> as the <i>.changes</i> file, allowing for the <i>.changes</i> files produced by <b>dpkg-cross</b>.</dd> 
<dt><b>--path </b><i>remote-path</i></dt> 
<dd>Specify a path to the GPG binary on the remote host.</dd> 
<dt><b>--help</b>, <b>--version</b></dt> 
<dd>Show help message and version information respectively.</dd> 
<dt><b>Other options</b></dt> 
<dd>All other options are passed on to <b>debsign</b> on the remote machine.</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<p>The two configuration files <i>/etc/devscripts.conf</i> and <i>~/.devscripts</i> are sourced in that order to set configuration variables. Command line options can be used to override configuration file settings. Environment variable settings are ignored for this purpose. The currently recognised variables are:</p>
<dl> 
<dt><b>DEBRSIGN_PGP_PATH</b></dt> 
<dd>Equivalent to passing <b>--path</b> on the command line (see above.)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>debsign</b>(1), <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This program was written by Julian Gilbey &lt;jdg@debian.org&gt; and is copyright under the GPL, version 2 or later.</p>
