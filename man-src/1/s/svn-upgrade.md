---
title: "svn-upgrade(1)"
name: "svn-upgrade"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svn-upgrade/"
description: "svn-upgrade – upgrade source package from a new upstream revision"
---

<p>svn-upgrade – upgrade source package from a new upstream revision</p> <h2>SYNOPSIS</h2>
<pre><code>svn-upgrade newsource [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>svn-upgrade</b> modifies a Debian package source located in a Subversion repository, upgrading it to a new upstream release. The repository filesystem tree must be in the format created by <b>svn-inject</b>.</p> <h2>OPTIONS</h2>
<p><b>svn-upgrade</b> accepts the following options on the command-line:</p>
<p><b>-V STRING</b> | <b>--version STRING</b></p>
<p>Forces a different upstream version string</p><p>Default: Off.</p> <p><b>-c</b> | <b>--clean</b></p>
<p>Runs <b>make clean</b> and removes the debian/ directory in the new source.</p><p>Default: Off.</p> <p><b>-P STRING</b> | <b>--packagename STRING</b></p>
<p>Forces a different package name</p><p>Default: Off.</p> <p><b>-v</b> | <b>--verbose</b></p>
<p>More verbose program output</p><p>Default: Off.</p> <p><b>-r</b> | <b>--replay-conflicting</b></p>
<p>Extra cleanup run: replaces all conflicting files with upstream versions. Review of <b>svn status</b> output before doing that could make sense.</p><p>Default: Off.</p> <p><b>-N</b> | <b>--noautodch</b></p>
<p>Upgrade without making a new changelog entry.</p><p>Default: Make the changelog entry.</p> <p><b>-u</b> | <b>--uscan</b></p>
<p>Use <b>uscan</b> to download the new version.</p>
<p><b>--noninteractive</b></p>
<p>Turn off interactive mode.</p>
<p><b>--ignoreerrors</b></p>
<p>In noninteractive mode, ignore errors.</p>
<p><b>--ignored-files-action STRING</b></p>
<p>Make files that are ignored due to subversion ignore patterns to be 'import'ed or 'skip'ed.</p>
<p><b>-e</b> | <b>--auto-epoch</b></p>
<p>Automatically increase version epoch if the new upstream version is not greater than the current.</p>
<p><b>--debclean</b></p>
<p>Run <b>debclean</b> before merging the new upstream source.</p>
<p>Tarballs must be compressed with <b>gzip</b> or <b>bzip2</b>.</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/svn-buildpackage/</b>()</p>
<p>The svn-buildpackage HOWTO manual</p>
<p><b><a href="/docs/linux/man/1-svn/">svn</a></b>(1)</p>
<p>Subversion command line client tool</p>
<p><b>svn-buildpackage</b>(1)</p>
<p>build Debian packages from SVN repository</p> <h2>AUTHORS</h2>
<p><b>Eduard Bloch</b></p>
<p>This manual page was written by Eduard Bloch in roff.</p>
<p><b>Goneri Le Bouder</b></p>
<p>Converted manpages to SGML.</p>
<p><b>Neil Williams</b></p>
<p>Converted manpages to DocBook XML and current Debian maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009 Eduard Bloch</p>
